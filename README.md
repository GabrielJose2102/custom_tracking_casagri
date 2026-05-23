# 🚀 Custom Tracking - Auditoría Dinámica para Odoo 18

![Odoo](https://img.shields.io/badge/Odoo-18.0-714B67?style=for-the-badge&logo=odoo&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Production--Ready-success?style=for-the-badge)

Este módulo automatiza la trazabilidad de datos en Odoo, activando dinámicamente el seguimiento de cambios (Chatter) en los modelos más críticos de la operación empresarial.

---

## 📑 1. Cabecera de Presentación

*   **Nombre Técnico:** `custom_tracking`
*   **Nombre Comercial:** Dynamic Field Tracking Enabler
*   **Autor:** **Ing Gabriel Torrealba (Software Engineer)**
*   **Sistema:** Odoo 18.0 (Community & Enterprise)
*   **Lenguajes:** Python 🐍
*   **Orientación:** Trazabilidad, Auditoría de Datos y Seguridad de la Información.
*   **Problema que resuelve:** Por defecto, Odoo solo registra cambios en un puñado de campos seleccionados. Configurar manualmente el seguimiento para cada campo de cada modelo es una tarea tediosa, propensa a errores y difícil de mantener. Este módulo elimina esa fricción al habilitar el seguimiento masivo de forma programática.

---

## 💼 2. Lógica de Negocio (Para Clientes)

En cualquier organización, la integridad de la información es un activo crítico. ¿Alguna vez ha necesitado saber quién cambió el precio de un producto, quién modificó la cuenta de un diario o cuándo se editó la referencia de un lote de inventario?

Con **Dynamic Field Tracking**, su empresa obtiene:
*   **Auditoría Total:** Cada modificación en campos clave queda registrada automáticamente en el panel de comunicación (Chatter) del documento.
*   **Responsabilidad (Accountability):** El sistema guarda el historial con el usuario, la fecha, el valor anterior y el valor nuevo.
*   **Transparencia Operativa:** Reduzca errores humanos y facilite la resolución de discrepancias en datos maestros de productos, finanzas e inventarios.

---

## 🛠️ 3. Explicación Técnica (Para Desarrolladores)

El módulo implementa una extensión dinámica del registro de modelos de Odoo mediante el uso de hooks de registro.

### Detalles de la Implementación:
*   **Inyección vía `_register_hook`:** Se sobrescribe el método `_register_hook` en los modelos `product.template`, `product.product`, `stock.lot` y `account.journal`. Este método se ejecuta cuando el registro de Odoo está listo pero antes de que los modelos se congelen para su uso en la sesión.
*   **Filtrado por Tipos de Campo:** Para evitar el seguimiento de campos técnicos innecesarios o no compatibles, el script valida los campos contra una tupla de tipos específicos (`Char`, `Float`, `Boolean`, `Many2one`, `One2many`, `Date`, `Datetime`, `Selection`).
*   **Modificación en Tiempo de Carga:** El código itera sobre el diccionario `self._fields` y establece la propiedad `tracking = True` de forma programática. Esto asegura que incluso los campos añadidos por otros módulos de terceros en estos modelos hereden automáticamente la capacidad de seguimiento.

```python
# Fragmento clave de la lógica:
for fname, field in self._fields.items():
    if isinstance(field, field_types):
        field.tracking = True
```

---

## 📖 4. Explicación de Uso (Funcional / Implementadores)

El módulo está diseñado bajo la filosofía **"Plug & Play"** (instalar y usar), por lo que no requiere configuración manual por parte del usuario.

1.  **Instalación:** Instale el módulo `custom_tracking` desde el tablero de aplicaciones.
2.  **Alcance:** El seguimiento se activará automáticamente para:
    *   **Catálogo de Productos:** Cambios en descripciones, categorías, precios y variantes.
    *   **Inventario:** Seguimiento detallado en Lotes y Números de Serie.
    *   **Contabilidad:** Auditoría en la configuración de Diarios Contables.
3.  **Verificación:**
    *   Abra cualquier registro de los modelos mencionados.
    *   Realice un cambio en cualquier campo (por ejemplo, el nombre de un producto).
    *   Desplácese a la sección inferior (Chatter) y observará una nota del sistema indicando: `Nombre: Valor Antiguo -> Valor Nuevo`.

---
*Desarrollado con excelencia técnica para garantizar la integridad de los datos en Odoo.*

**© 2024 Ing Gabriel Torrealba**