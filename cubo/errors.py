"""Erros compartilhados entre as partes do Cubô."""


class SetupError(Exception):
    """Configuração incompleta. A mensagem diz ao usuário como corrigir."""


class MissingVoiceModel(SetupError):
    """É preciso instalar ou corrigir o modelo antes de ligar a voz."""
