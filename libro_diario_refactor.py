from typing import List, Dict

class LibroDiario:
    """Gestiona un libro diario de transacciones."""

    def __init__(self) -> None:
        """
        Inicializa la lista de transacciones.
        
        Cambio: Se añadió type hint para mejorar claridad (List[Dict[str, object]]).
        """
        self.transacciones: List[Dict[str, object]] = []

    def agregar_transaccion(
        self,
        fecha: str,
        descripcion: str,
        monto: float,
        tipo_transaccion: str,
    ) -> None:
        """
        Agrega una transacción al libro diario.

        Args:
            fecha (str): Fecha de la transacción.
            descripcion (str): Breve descripción.
            monto (float): Valor positivo de la transacción.
            tipo_transaccion (str): 'ingreso' o 'egreso'.

        Raises:
            ValueError: Si tipo_transaccion no es válido o monto <= 0.

        Cambios realizados:
        - Validación de tipo_transaccion para aceptar solo 'ingreso' o 'egreso'.
        - Validación de monto para que sea positivo.
        - Type hints añadidos para todos los parámetros y retorno.
        - Docstring añadida para explicar entradas y excepciones.
        """
        # Validar tipo de transacción
        if tipo_transaccion not in ("ingreso", "egreso"):
            raise ValueError("El tipo de transacción debe ser 'ingreso' o 'egreso'.")

        # Validar monto positivo
        if monto <= 0:
            raise ValueError("El monto debe ser un número positivo.")

        # Agregar la transacción
        self.transacciones.append(
            {
                "fecha": fecha,
                "descripcion": descripcion,
                "monto": monto,
                "tipo": tipo_transaccion,
            }
        )

    def calcular_totales(self) -> Dict[str, float]:
        """
        Calcula totales de ingresos y egresos.

        Returns:
            dict: Diccionario con 'total_ingresos' y 'total_egresos'.

        Cambios realizados:
        - Separación de lógica de cálculo de presentación (antes retornaba string).
        - Añadido type hint en el retorno para indicar diccionario de floats.
        """
        total_ingresos: float = 0
        total_egresos: float = 0

        for transaccion in self.transacciones:
            if transaccion["tipo"] == "ingreso":
                total_ingresos += transaccion["monto"]
            else:
                total_egresos += transaccion["monto"]

        return {"total_ingresos": total_ingresos, "total_egresos": total_egresos}

    def mostrar_resumen(self) -> str:
        """
        Genera un resumen legible de los totales de ingresos y egresos.

        Returns:
            str: Texto formateado con totales.

        Cambios realizados:
        - Método separado de calcular_totales para mantener principio de responsabilidad única.
        - Mantiene la presentación sin afectar la lógica interna.
        """
        totales: Dict[str, float] = self.calcular_totales()
        return (
            f"Total ingresos: {totales['total_ingresos']} "
            f"Total egresos: {totales['total_egresos']}"
        )


# Cambios realizados en todo el archivo:
# 1. Nombres descriptivos en español (agregar_transaccion, obtener_totales)
# 2. Indentación y estilo PEP8 corregidos.
# 3. Docstrings agregados para clase y métodos.
# 4. Validación de tipo de transacción y montos positivos.
# 5. Separación de lógica de cálculo (calcular_totales) y presentación (mostrar_resumen).
# 6. Type hints añadidos a métodos y atributos.
# 7. Comentarios explicativos para cada cambio realizado.



