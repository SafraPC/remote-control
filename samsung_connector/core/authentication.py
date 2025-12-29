"""Gerenciamento de tokens de autenticação"""

import json
import os
from typing import Optional


class TokenManager:
    """Gerencia tokens de autenticação da TV Samsung"""
    
    def __init__(self, tv_ip: str, debug: bool = False):
        self.tv_ip = tv_ip
        self.debug = debug
        self.token: Optional[str] = None
        self.token_file = f".samsung_tv_token_{tv_ip.replace('.', '_')}.txt"
        self._load_token()
    
    def load_token(self) -> bool:
        """Carrega token salvo do arquivo"""
        return self._load_token()
    
    def _load_token(self) -> bool:
        try:
            if os.path.exists(self.token_file):
                with open(self.token_file, 'r') as f:
                    self.token = f.read().strip()
                if self.debug:
                    print(f"[DEBUG] Token carregado: {self.token[:20]}...")
                return True
        except Exception as e:
            if self.debug:
                print(f"[DEBUG] Erro ao carregar token: {e}")
        return False
    
    def save_token(self, token: str) -> bool:
        """Salva token no arquivo"""
        try:
            with open(self.token_file, 'w') as f:
                f.write(token)
            self.token = token
            if self.debug:
                print(f"[DEBUG] Token salvo: {self.token_file}")
            return True
        except Exception as e:
            if self.debug:
                print(f"[DEBUG] Erro ao salvar token: {e}")
            return False
    
    def extract_token_from_message(self, data: dict) -> Optional[str]:
        """Extrai token de uma mensagem da TV"""
        if not isinstance(data, dict) or "data" not in data:
            return None
        
        data_field = data["data"]
        
        if isinstance(data_field, dict) and "token" in data_field:
            return data_field["token"]
        
        if isinstance(data_field, str):
            try:
                parsed = json.loads(data_field)
                if isinstance(parsed, dict) and "token" in parsed:
                    return parsed["token"]
            except:
                if len(data_field) > 10:
                    return data_field
        
        return None
    
    def has_token(self) -> bool:
        """Verifica se tem token disponível"""
        return self.token is not None and len(self.token) > 0
    
    def clear_token(self):
        """Remove token salvo"""
        self.token = None
        try:
            if os.path.exists(self.token_file):
                os.remove(self.token_file)
        except:
            pass

