"""Classe principal para conectar e controlar TVs Samsung"""

import base64
import json
import time
import urllib.request
from typing import Optional, Callable

from .authentication import TokenManager
from .connection import WebSocketConnection


class SamsungTVConnector:
    """Conector principal para TVs Samsung"""
    
    def __init__(self, tv_ip: str, app_name: str = "SamsungConnector", debug: bool = True):
        self.tv_ip = tv_ip
        self.app_name = app_name
        self.app_name_b64 = base64.b64encode(app_name.encode()).decode()
        self.api_url = f"http://{tv_ip}:8001/api/v2/"
        self.debug = debug
        
        self.token_manager = TokenManager(tv_ip, debug)
        self.ws_connection = WebSocketConnection(tv_ip, self.app_name_b64, use_secure=True, debug=debug)
        
        self.ws = None
        self.connected = False
        self.authorized = False
        
        self.on_message_callback: Optional[Callable] = None
        self.on_error_callback: Optional[Callable] = None
        self.on_close_callback: Optional[Callable] = None
    
    def set_on_message(self, callback: Callable):
        """Define callback para mensagens recebidas"""
        self.on_message_callback = callback
    
    def set_on_error(self, callback: Callable):
        """Define callback para erros"""
        self.on_error_callback = callback
    
    def set_on_close(self, callback: Callable):
        """Define callback para fechamento de conexão"""
        self.on_close_callback = callback
    
    def _wake_tv(self) -> bool:
        """Faz requisição HTTP inicial para despertar a TV"""
        if self.debug:
            print(f"[DEBUG] Fazendo requisição HTTP para despertar TV...")
        
        try:
            req = urllib.request.Request(self.api_url)
            req.add_header('User-Agent', 'Mozilla/5.0')
            req.add_header('Accept', '*/*')
            req.add_header('Connection', 'keep-alive')
            
            with urllib.request.urlopen(req, timeout=3) as response:
                data = response.read().decode('utf-8')
                if self.debug:
                    try:
                        parsed = json.loads(data)
                        print(f"[DEBUG] Resposta TV: {json.dumps(parsed, indent=2)}")
                    except:
                        print(f"[DEBUG] Resposta TV: {data[:500]}")
                print(f"✅ TV respondeu (status: {response.getcode()})")
                return True
        except Exception as e:
            if self.debug:
                print(f"[DEBUG] Erro ao acessar TV: {e}")
            print(f"⚠️  Não foi possível acessar TV via HTTP")
            return False
    
    def _on_open(self, ws):
        """Callback quando a conexão é aberta"""
        self.connected = True
        self.ws_connection.connected = True
        print(f"✅ Conectado à TV Samsung em {self.tv_ip}")
    
    def _on_message(self, ws, message):
        """Callback quando uma mensagem é recebida"""
        if self.debug:
            print(f"[DEBUG] Mensagem recebida: {message}")
        
        try:
            data = json.loads(message)
            event = data.get("event") if isinstance(data, dict) else None
            
            if event == "ms.channel.unauthorized":
                self.authorized = False
                print("⚠️  TV não autorizou ainda. Aceite na TV!")
            elif event == "ms.channel.connect":
                self.authorized = True
                token = self.token_manager.extract_token_from_message(data)
                if token:
                    self.token_manager.save_token(token)
                    print(f"✅ Autorizado! Token salvo: {token[:20]}...")
                else:
                    print("✅ Autorizado pela TV!")
            
            if self.on_message_callback:
                self.on_message_callback(data)
        except Exception as e:
            if self.debug:
                print(f"[DEBUG] Erro ao processar mensagem: {e}")
            if self.on_message_callback:
                self.on_message_callback(message)
    
    def _on_error(self, ws, error):
        """Callback quando ocorre um erro"""
        if self.debug:
            print(f"[DEBUG] Erro: {error}")
        if self.on_error_callback:
            self.on_error_callback(error)
        elif "close opcode" not in str(error):
            print(f"Erro na conexão: {error}")
    
    def _on_close(self, ws, close_status_code, close_msg):
        """Callback quando a conexão é fechada"""
        self.connected = False
        self.ws_connection.connected = False
        if self.debug:
            print(f"[DEBUG] Conexão fechada: {close_status_code}")
        if self.on_close_callback:
            self.on_close_callback(close_status_code, close_msg)
    
    def connect(self, timeout: int = 5, wake_tv: bool = True, 
                wait_for_auth: bool = False, max_retries: int = 5) -> bool:
        """Conecta à TV Samsung"""
        try:
            if wake_tv:
                print("Despertando TV...")
                self._wake_tv()
                time.sleep(0.5)
            
            url = self.ws_connection.build_url(self.token_manager.token)
            self.ws = self.ws_connection.create_websocket(
                url, self._on_open, self._on_message, 
                self._on_error, self._on_close
            )
            
            if not self.ws_connection.start_connection(self.ws, timeout):
                return False
            
            print("Aguardando resposta da TV...")
            time.sleep(2.0)
            
            if not self.authorized and wait_for_auth:
                return self._wait_and_retry(max_retries, timeout)
            
            return self.connected and self.authorized
            
        except Exception as e:
            print(f"Erro ao conectar: {e}")
            return False
    
    def _wait_and_retry(self, max_retries: int, timeout: int) -> bool:
        """Aguarda autorização e tenta reconectar"""
        retry_count = 0
        
        while retry_count < max_retries and not self.authorized:
            retry_count += 1
            print(f"\n{'='*60}")
            print(f"🔄 Tentativa {retry_count}/{max_retries}")
            print("⏳ Aceite o popup na TV usando o controle remoto!")
            print(f"{'='*60}")
            
            start_time = time.time()
            while (time.time() - start_time) < 15:
                time.sleep(0.5)
                if self.authorized and self.token_manager.has_token():
                    print("✅ Autorizado! Reconectando com token...")
                    time.sleep(1)
                    return self._reconnect(timeout)
            
            print("🔄 Reconectando...")
            time.sleep(3)
            if self.ws:
                try:
                    self.ws.close()
                except:
                    pass
            
            self.connected = False
            self.authorized = False
            return self._reconnect(timeout)
        
        return self.authorized
    
    def _reconnect(self, timeout: int) -> bool:
        """Reconecta à TV"""
        url = self.ws_connection.build_url(self.token_manager.token)
        self.ws = self.ws_connection.create_websocket(
            url, self._on_open, self._on_message,
            self._on_error, self._on_close
        )
        return self.ws_connection.start_connection(self.ws, timeout)
    
    def send_key(self, key: str) -> bool:
        """Envia uma tecla para a TV"""
        if not self.ws:
            print("Não conectado. Use connect() primeiro.")
            return False
        
        return self.ws_connection.send_command(self.ws, "ms.remote.control", key)
    
    def disconnect(self):
        """Desconecta da TV"""
        if self.ws:
            self.ws.close()
            self.connected = False
    
    def __enter__(self):
        """Context manager entry"""
        self.connect()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit"""
        self.disconnect()
