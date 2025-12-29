"""Gerenciamento de conexão WebSocket"""

import websocket
import json
import ssl
import time
import threading
from typing import Optional, Callable


class WebSocketConnection:
    """Gerencia conexão WebSocket com a TV"""
    
    def __init__(self, tv_ip: str, app_name_b64: str, use_secure: bool = True, debug: bool = False):
        self.tv_ip = tv_ip
        self.app_name_b64 = app_name_b64
        self.use_secure = use_secure
        self.debug = debug
        self.ws_url = f"ws://{tv_ip}:8001/api/v2/channels/samsung.remote.control"
        self.wss_url = f"wss://{tv_ip}:8002/api/v2/channels/samsung.remote.control"
        self.ws: Optional[websocket.WebSocketApp] = None
        self.connected = False
    
    def build_url(self, token: Optional[str] = None) -> str:
        """Constrói URL do WebSocket"""
        base_url = self.wss_url if (self.use_secure or token) else self.ws_url
        url = f"{base_url}?name={self.app_name_b64}"
        
        if token:
            url += f"&token={token}"
        
        if self.debug:
            protocol = "WSS" if (self.use_secure or token) else "WS"
            print(f"[DEBUG] URL WebSocket ({protocol}): {url}")
        
        return url
    
    def create_websocket(self, url: str, on_open: Callable, on_message: Callable,
                        on_error: Callable, on_close: Callable) -> websocket.WebSocketApp:
        """Cria instância do WebSocketApp"""
        headers = {"Origin": "http://localhost"}
        return websocket.WebSocketApp(
            url,
            on_open=on_open,
            on_message=on_message,
            on_error=on_error,
            on_close=on_close,
            header=headers
        )
    
    def get_ssl_options(self) -> dict:
        """Retorna opções SSL para WSS"""
        if self.use_secure:
            return {
                "cert_reqs": ssl.CERT_NONE,
                "check_hostname": False
            }
        return {}
    
    def start_connection(self, ws: websocket.WebSocketApp, timeout: int = 5) -> bool:
        """Inicia conexão WebSocket em thread separada"""
        sslopt = self.get_ssl_options()
        
        def run_ws():
            ws.run_forever(sslopt=sslopt if sslopt else None)
        
        thread = threading.Thread(target=run_ws)
        thread.daemon = True
        thread.start()
        
        start_time = time.time()
        while not self.connected and (time.time() - start_time) < timeout:
            time.sleep(0.1)
        
        return self.connected
    
    def send_command(self, ws: websocket.WebSocketApp, command: str, key: str) -> bool:
        """Envia comando para a TV"""
        payload = {
            "method": command,
            "params": {
                "Cmd": "Click",
                "DataOfCmd": key,
                "Option": "false",
                "TypeOfRemote": "SendRemoteKey"
            }
        }
        
        try:
            payload_str = json.dumps(payload)
            if self.debug:
                print(f"[DEBUG] Enviando comando: {json.dumps(payload, indent=2)}")
            ws.send(payload_str)
            return True
        except Exception as e:
            if self.debug:
                print(f"[DEBUG] Erro ao enviar: {e}")
            return False

