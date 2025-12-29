# Samsung TV Connector

Biblioteca Python para controlar TVs Samsung via WebSocket através da API de controle remoto.

## 🚀 Características

- ✅ Suporte para TVs Samsung modernas (Tizen OS)
- ✅ Autenticação automática com token
- ✅ Suporte WSS (WebSocket seguro) na porta 8002
- ✅ Persistência de token entre sessões
- ✅ Interface simples e intuitiva
- ✅ Logs detalhados para debug

## 📦 Instalação

```bash
pip install -r requirements.txt
```

## 🔧 Requisitos

- Python 3.6+
- websocket-client
- TV Samsung com Smart TV habilitada e conectada à mesma rede

## 🎯 Como Usar

### Executar o programa principal

```bash
# Com IP como argumento
python start.py 192.168.0.151

# Ou sem argumento (será solicitado)
python start.py
```

### Usar como biblioteca

```python
from samsung_connector import SamsungTVConnector, KEY_POWER

# Método simples
tv = SamsungTVConnector("192.168.0.151")
if tv.connect():
    tv.send_key(KEY_POWER)
    tv.disconnect()

# Método recomendado (context manager)
with SamsungTVConnector("192.168.0.151") as tv:
    if tv.connected:
        tv.send_key(KEY_POWER)
```

## 📋 Comandos Disponíveis

### Navegação
- `KEY_UP`, `KEY_DOWN`, `KEY_LEFT`, `KEY_RIGHT`
- `KEY_ENTER`, `KEY_RETURN`, `KEY_HOME`, `KEY_MENU`, `KEY_BACK`

### Volume e Canal
- `KEY_VOLUP`, `KEY_VOLDOWN`, `KEY_MUTE`
- `KEY_CHUP`, `KEY_CHDOWN`

### Controle de Mídia
- `KEY_PLAY`, `KEY_PAUSE`, `KEY_STOP`
- `KEY_FF`, `KEY_REWIND`, `KEY_PREV`, `KEY_NEXT`

### Outros
- `KEY_POWER` - Liga/Desliga a TV
- `KEY_0` até `KEY_9` - Números
- `KEY_SOURCE`, `KEY_GUIDE`, `KEY_INFO`, `KEY_TOOLS`, `KEY_EXIT`
- `KEY_RED`, `KEY_GREEN`, `KEY_YELLOW`, `KEY_BLUE`

Veja `commands.py` para lista completa.

## 🔐 Autenticação

### Primeira Conexão

1. Execute o programa
2. Quando perguntar se quer aguardar autorização, digite `s`
3. Um popup aparecerá na TV
4. Aceite usando o controle remoto
5. O token será salvo automaticamente

### Próximas Conexões

O token é salvo automaticamente em `.samsung_tv_token_<IP>.txt`. Nas próximas conexões, você não precisará aceitar novamente.

## 📚 API

### SamsungTVConnector

#### `__init__(tv_ip: str, app_name: str = "SamsungConnector", debug: bool = True)`

Inicializa o conector.

**Parâmetros:**
- `tv_ip`: IP da TV Samsung
- `app_name`: Nome da aplicação
- `debug`: Se True, mostra logs detalhados

#### `connect(timeout: int = 5, wake_tv: bool = True, wait_for_auth: bool = False, max_retries: int = 5) -> bool`

Conecta à TV Samsung.

**Parâmetros:**
- `timeout`: Timeout para conexão em segundos
- `wake_tv`: Se True, faz requisição HTTP inicial
- `wait_for_auth`: Se True, aguarda autorização e tenta múltiplas vezes
- `max_retries`: Número máximo de tentativas

**Retorna:** `True` se conectado e autorizado

#### `send_key(key: str) -> bool`

Envia uma tecla para a TV.

**Parâmetros:**
- `key`: Código da tecla (ex: `KEY_POWER`)

**Retorna:** `True` se enviado com sucesso

#### `disconnect()`

Desconecta da TV.

## 🏗️ Estrutura do Projeto

```
samsung_connector/
├── __init__.py              # Exportações principais
├── commands.py              # Constantes de comandos
├── start.py                 # Ponto de entrada principal
├── core/                    # Módulos principais
│   ├── __init__.py
│   ├── connector.py         # Classe principal
│   ├── authentication.py    # Gerenciamento de tokens
│   └── connection.py        # Lógica de WebSocket
├── cli/                     # Interface de linha de comando
│   └── __init__.py
├── README.md                # Documentação
├── requirements.txt          # Dependências
└── .gitignore               # Arquivos ignorados pelo Git
```

## ⚙️ Configuração da TV

Para melhor experiência:

1. Acesse: `Configurações` > `Geral` > `Gerenciador de Dispositivos Externos`
2. Ative: `Permitir controle por IP`
3. Configure: `Notificação de Acesso` para `Somente na primeira vez`

## 🔍 Troubleshooting

### TV não conecta

- Verifique se o IP está correto
- Certifique-se de que a TV está na mesma rede
- Verifique se Smart TV está habilitada
- Tente desabilitar firewall temporariamente

### Token não funciona

- Delete o arquivo `.samsung_tv_token_<IP>.txt`
- Execute novamente e aceite na TV

### Comandos não funcionam

- Certifique-se de que a conexão foi autorizada
- Verifique os logs de debug
- Tente reconectar

## 📝 Notas Importantes

- **TVs modernas (2019+)**: Exigem WSS (porta 8002) - já configurado automaticamente
- **Token**: É salvo automaticamente após primeira autorização
- **Conexão**: Pode levar alguns segundos na primeira vez

## 📄 Licença

Este projeto é de código aberto e está disponível para uso livre.
