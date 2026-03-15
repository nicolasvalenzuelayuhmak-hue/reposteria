from config import Config

def notificar_whatsapp(pedido: dict) -> bool:
    """
    Envía notificación por WhatsApp al número configurado.
    TODO: integrar con Twilio o WhatsApp Business API.
    """
    if not Config.WHATSAPP_NUMERO:
        print("[WhatsApp] Número no configurado, omitiendo notificación.")
        return False

    mensaje = (
        f"🎂 Nuevo pedido de {pedido['Nombre']}\n"
        f"🍰 Torta: {pedido['Torta']}\n"
        f"🍮 Relleno: {pedido['Relleno']}\n"
        f"✨ Decoración: {pedido['Decoracion']}\n"
        f"💰 Total: ${pedido.get('Total', '-')}\n"
        f"📅 Fecha: {pedido.get('Fecha', '-')}"
    )

    # Aquí irá la integración con Twilio
    # client.messages.create(to=Config.WHATSAPP_NUMERO, body=mensaje)
    print(f"[WhatsApp] Mensaje listo para enviar:\n{mensaje}")
    return True


def notificar_email(pedido: dict) -> bool:
    """
    Envía confirmación por email al cliente.
    TODO: configurar Gmail o SendGrid.
    """
    if not Config.EMAIL_REMITENTE:
        print("[Email] Email no configurado, omitiendo notificación.")
        return False

    # Aquí irá la integración con smtplib o SendGrid
    print(f"[Email] Email listo para enviar a {pedido.get('Email', 'sin email')}")
    return True
