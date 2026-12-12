"""Excepciones de negocio independientes de HTTP."""


class ErrorDeDominio(Exception):
    """Excepción base del dominio."""


class DatosNoValidos(ErrorDeDominio):
    """Datos de entrada incorrectos."""


class SinDisponibilidad(ErrorDeDominio):
    """No hay profesionales disponibles."""


class CitaNoEncontrada(ErrorDeDominio):
    """La cita solicitada no existe."""


class OperacionNoPermitida(ErrorDeDominio):
    """La operación no está permitida."""
