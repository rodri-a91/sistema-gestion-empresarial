# SGE · Apuntes para el examen tipo test

> Versión condensada de `Apuntes-SGE.md`, reordenada según las **55 preguntas de ejemplo** que dio el profesor.
> - **(P12)** = número de la pregunta de ejemplo que cae sobre ese punto.
> - ✅ = la respuesta correcta en el test de ejemplo · ❌ = el distractor que pusieron.
> - 🆕 = tema que **no está en las diapositivas 1–9** (sale en las preguntas; probablemente es de la sesión 10).

---

## 0. Qué se deduce de las preguntas de ejemplo

### 0.1 Reparto por sesión: entra todo
| Sesión | Nº preguntas | Preguntas |
|---|---|---|
| 1 · ERP y dato único | 6 | 9, 11, 16, 20, 44, 50 |
| 2 · Mercado, licencias, despliegue | 7 | 3, 5, 18, 29, 47, 52, 54 |
| 3 · Arquitectura técnica | 5 | 8, 28, 34, 37, 38 |
| 4 · Odoo Education | 3 | 6, 24, 33 |
| 5 · Sandbox, backups, seguridad | 5 | 1, 17, 26, 36, 53 |
| 6 · Datos maestros e importación | 7 | 15, 25, 39, 45, 46, 48, 55 |
| 7 · CRM y ventas | 8 | 7, 10, 12, 13, 22, 23, 31, 49 |
| 8 · Facturación y cobros | 3 | 2, 21, 40 |
| 9 · Compras (P2P) | 6 | 4, 30, 32, 35, 41, 42 |
| 🆕 Inventario / almacén | 5 | 14, 19, 27, 43, 51 |

**Conclusión:** las preguntas están **bastante repartidas**, así que no puedes saltarte ninguna sesión. Lo que más pesa es la parte de **procesos en Odoo (sesiones 6–10: 29 de 55)**. Y ojo: hay **5 preguntas de inventario** que tus apuntes no cubrían (ver sección 10).

### 0.2 Tendencias en las respuestas
- **Letra correcta:** a = 16, b = 14, c = 14, d = 10 (sin contar la 53, que solo trae una opción). Con 54 preguntas es un reparto normal: **no hay ninguna letra favorita**. No te fíes de "en la duda, la c".
- **Longitud:** la correcta suele ser de las largas, pero hay muchas excepciones (Tier 1, Staging, FEFO, `res.partner`, `product.product`…). **No sirve como regla.**
- ✅ **Lo que sí se repite (y te sirve):**
  1. **Los distractores usan absolutos o atajos:** "*solo* al…", "convertir *todas*…", "externaliza *por completo*…", "*sin* revisar…", "*sin* intervención del cliente", "mantener *en secreto*…", "*sin* iniciar sesión…". **Ninguna respuesta correcta lleva "solo", "todas" o "sin".**
  2. **Gana la buena práctica:** probar antes en sandbox o staging, hacer backup *antes* del cambio, comprobarlo entrando como el usuario real, implicar a los usuarios clave, crear primero las tablas relacionadas.
  3. **Los distractores son conceptos reales de otro tema** (FEFO como respuesta a una pregunta de putaway, el manifiesto en una de `ir.rule`, `product.template` en una de variantes). No basta con que "te suene": tienes que saber **qué hace exactamente** cada término.
  4. **3 preguntas son de cálculo** (P22, P31, P51) y salen fáciles si sabes la fórmula (ver 0.3).

### 0.3 Las tres fórmulas
| Cálculo | Fórmula | Ejemplo del test |
|---|---|---|
| **Ingreso esperado** (P31) | valor × probabilidad | 8.000 € × 25 % = **2.000 €** |
| **Stock pronosticado** (P22) | físico **+** recepciones previstas **−** entregas reservadas | 40 + 15 − 9 = **46** |
| **Regla de stock mínimo** (P51) | si pronosticado < mín → pedir hasta el **máx**: máx − pronosticado (redondeado al múltiplo) | mín 5, máx 20, pronosticado 2 → 20 − 2 = **18** |

> Trampas típicas del cálculo: en el de stock, 31 resta las dos cosas y 55 las suma; en el de la regla, 3 lleva solo hasta el mínimo y 15 es máx − mín.

---

## 1. Informática de gestión y ERP

- **ERP** = *Enterprise Resource Planning*: sistema integrado en el que todos los módulos comparten **una base de datos central**.
- **SSOT / Dato único** (P9): el dato se introduce **una sola vez** y lo reutilizan todos los módulos.
  ✅ "Registrar la venta una vez y reutilizar el registro" · ❌ sincronizar hojas cada noche, enviar copias para volver a registrar, una ficha por módulo.
- **Islas de información:** silos sin lenguaje común → duplicidad, incoherencia, errores humanos y pérdida de tiempo.
- **Etapas:** contabilidad (años 60–70) → ICS → MRP (PMP + BOM) → MRP II → ERP.
- **Uso operativo vs. estratégico** (P16): lo **estratégico** es *decidir* (✅ proyectar la producción para decidir si ampliar capacidad). Registrar entradas, calcular nóminas con reglas fijas o emitir facturas es **operativo**.
- **Front Office vs. Back Office** (P11):
  - Front (de cara al cliente): Ventas, Marketing, Atención al cliente, E-commerce, TPV.
  - **Back (interno): Compras, Contabilidad**, Finanzas, Almacén, RR. HH., Producción. ✅ "Compras y contabilidad".
- **Datos maestros vs. transaccionales** (P20, P48):
  - Maestros (estáticos): **ficha de cliente o proveedor**, producto, plan de cuentas, empleado.
  - Transaccionales (del día a día): pedidos, albaranes, facturas, asientos, **movimientos de almacén**.
  - Truco: si es un *documento o un movimiento con fecha* es transaccional; si es una *ficha* es maestro.
- **Trazabilidad** (P44): el recorrido pedido → albarán → factura se sigue gracias a los **vínculos relacionales** entre registros (PK/FK). ❌ la fecha de creación por sí sola, ordenar por importe.
- **Auditoría** (P50): para saber **quién modificó qué y cuándo** se mira el **registro de auditoría** (en Odoo, el *chatter*).

---

## 2. Mercado ERP: tiers, licencias y despliegue

- **Tiers** (P5): **Tier 1** es para multinacionales (multisociedad, volumen altísimo), Tier 2 para medianas empresas y Tier 3 para pymes. ❌ "no se puede saber sin conocer el alojamiento": el tier va por tamaño y complejidad, no por dónde se aloja.
- **Horizontal vs. vertical** (P47, P54):
  - **Horizontal:** cubre **procesos comunes a empresas de sectores distintos**; es modular.
  - **Vertical:** viene **preconfigurado para un sector** (constructora → ERP vertical de construcción).
  - ❌ "flujos para una sola industria" describe el vertical, no el horizontal.
- **Open source** (P18): permite **revisar el código y modificarlo según la licencia**.
  ❌ No da soporte oficial gratis, ni el código de las extensiones comerciales (Enterprise), ni le pasa la migración al proveedor.
- **Odoo open-core:** Community (LGPLv3, gratis) + Enterprise (de pago, va encima de Community).
- **Vendor lock-in** (P29): **cambiar de ERP sale carísimo porque tus datos y procesos dependen del proveedor actual**. ❌ renovar hardware propio, tener varios partners (eso es justo lo contrario).
- **CapEx vs. OpEx** (P3):
  - **CapEx = comprar activos** → ✅ comprar servidores para instalarlos en la empresa (on-premise).
  - OpEx = alquilar o suscribirse → suscripción, pago por uso, mantenimiento recurrente en la nube.
- **TCO y regla del iceberg:** lo visible (licencias y hardware) suele ser ≤ 20 % del coste; el resto está oculto (consultoría, migración, formación, mantenimiento, pérdida de productividad).
- **Factor humano** (P52): el rechazo de la plantilla se reduce **implicando a los usuarios clave en las pruebas y formando**.
  ❌ pagar una licencia más cara, mantenerlo en secreto, probar solo con el equipo técnico.

---

## 3. Arquitectura técnica de Odoo

- **3 capas** (P37): **navegador = presentación** · **servidor Odoo (Python) = negocio** · **PostgreSQL = datos**. Los distractores son las mismas palabras cambiadas de sitio, así que apréndete el orden.
- **ORM** (P8): **mapea objetos y operaciones de Python sobre tablas y consultas SQL**. ❌ construir imágenes de contenedor, convertir plantillas en permisos, dar al navegador conexión directa a las tablas.
- **Relaciones** (P34):
  - **Many2one** = muchos pedidos → un cliente. **Se declara en el pedido** y crea la FK.
  - One2many = la relación inversa (un cliente ve sus pedidos); no crea columna.
  - Many2many = tabla intermedia (contactos ↔ etiquetas).
  - Truco: el campo se nombra **desde el modelo donde lo declaras**. En el pedido hay *un* cliente, así que es Many2one.
- **Docker Compose** (P28): **orquesta servicios separados (Odoo + PostgreSQL)** y la responsabilidad es **del equipo que aloja el sistema** (SSL, backups, seguridad). ❌ "externaliza las copias al proveedor": eso es Odoo Online.
- **Odoo.sh: Dev → Staging → Producción** (P38): para validar una integración **con una copia de la BD real** se usa **Staging**. Dev trabaja con datos de demo, y en producción no se prueba.
- **Comparativa de despliegues:**
  | | Odoo Online (SaaS) | Odoo.sh (PaaS) | Docker (self-hosted) |
  |---|---|---|---|
  | Servidores y backups | **Los gestiona Odoo** | Parcial | **Los gestionas tú** |
  | Código Python propio | ❌ (solo Studio) | ✅ | ✅ |

---

## 4. Odoo Education (práctica de clase)

- **Papel del alumno** (P6): **responsable técnico (CTO) de la pyme simulada**. ❌ usuario, proveedor, administrador de las cuentas de otros.
- **Quién gestiona los servidores y los backups en Odoo Online** (P24): **el proveedor, Odoo**. ❌ el alumno, el centro, el docente.
- **Activación** (P33): **el enlace de activación que llega al correo** confirma el registro y permite poner la contraseña de admin. Si no se pulsa, la BD caduca en 3 h.
- Otros datos: 24 meses gratis y renovable, al menos 1 acceso en los primeros 3 meses, país España (carga el PGC) y el docente como administrador secundario.

---

## 5. Sandbox, backups y seguridad

- **Cuándo hacer un punto de restauración** (P1): **ANTES** de una importación masiva, de instalar apps complejas o de **cambiar permisos**. ❌ "después del cambio, cuando ya ha fallado" o "solo al…".
- **Qué hace falta para restaurar** (P17): **volcado SQL + filestore** (los dos son inseparables). El SQL guarda los registros y el filestore los adjuntos. ❌ cualquier combinación con exportaciones CSV o PDFs.
- **Dónde probar un cambio** (P53): **en un sandbox aislado de producción** (BD duplicada).
- **Permisos en Odoo:**
  - `ir.model.access` (ACL): CRUD sobre el **modelo entero** ("¿puedes tocar esta tabla?").
  - **`ir.rule`** (P36): **reglas de registro**: limitan **qué registros concretos** ves, una vez que ya tienes acceso al modelo.
  - ❌ el manifiesto (son dependencias de módulos), la secuencia (numera documentos).
- **Comprobar la visibilidad de un perfil** (P26): **iniciar sesión como ese usuario en otra ventana (incógnito)** y probar lo que ve. ❌ mirar el menú con la sesión de admin.
- RBAC (permisos por rol), mínimos privilegios, SoD (quien aprueba la compra no paga; quien vende no toca el stock).
- Dependencias: `__manifest__.py` → `'depends': [...]`.

---

## 6. Datos maestros e importación (ETL)

- **ETL** (P39): Extracción → **Transformación** (limpiar, **quitar duplicados, unificar formatos** de fecha, NIF y teléfono) → Carga.
- **Orden de carga** (P15): primero **las tablas de soporte o referencia** (categorías, países, impuestos) y después productos y contactos. ✅ "Crear o importar las categorías de referencia". ❌ "cargarlas después sin revisar".
- **External ID** (P25): para **reimportar y actualizar sin duplicar** hay que **conservar el identificador externo** de cada registro. ❌ la posición de la fila, el precio anterior, la fecha en el nombre del archivo.
- **Cabecera no reconocida** (P45): "tef movil" → **se mapea manualmente la columna al campo** (`mobile`). ❌ marcarla como ID externo, borrar las cabeceras.
- Antes de importar: botón **Probar/Test** (valida en memoria, sin escribir en la BD).
- **Modelos:**
  - **`res.partner`** (P46): **clientes, proveedores y otros contactos en un solo modelo**.
  - `product.template` = plantilla · **`product.product` = variante concreta** (P55) · `product.category` = categoría · `product.pricelist` = tarifa.
  - `account.move` = facturas y asientos · `stock.picking` = albaranes.
- GIGO; criterios de calidad: completitud, unicidad y consistencia.
- Importación fallida: *soft deletion* (si no hay transacciones vinculadas) o *hard rollback* (restaurar el .zip).

---

## 7. CRM y ventas (Order-to-Cash I)

- **O2C culmina** (P49): **cuando se cobra la venta y se registra su efecto financiero**. ❌ la entrega, el envío del presupuesto, la confirmación (son fases intermedias).
- **Integrar CRM y ERP** (P23): **conecta el seguimiento comercial con inventario y facturación**. ❌ "convertir *todas* las oportunidades en facturas al crearlas".
- **BANT** (P13): Budget (presupuesto) · **Authority (capacidad de decisión)** · Need (necesidad) · Timeline (plazo).
- Lead y oportunidad son el mismo modelo (`crm.lead`); cambia el campo `type`.
- **Actividad programada en el chatter** (P7): llamada, reunión o correo **con fecha límite y responsable**. ❌ nota interna (no tiene fecha ni responsable). Colores: verde = futura, naranja = hoy, rojo = vencida.
- **Informe de motivos de pérdida** (P10): detecta patrones como "precio elevado".
- **Ingreso esperado** (P31) = valor × probabilidad.
- **Presupuesto desde la oportunidad** (P12): **reutiliza los datos comerciales y mantiene el vínculo** con la oportunidad. ❌ confirmar al crear, cobrar sin el cliente, reservar mercancía antes del pedido.
- Estados: Borrador → Presupuesto enviado → **Pedido de venta** (`sale.order`). Al confirmar: la oportunidad pasa a Ganada, se crea el albarán de salida y se reserva el stock.
- **Stock pronosticado** (P22) = físico + recepciones − reservas.
- Tarifas (`product.pricelist`): precio fijo por cliente, descuento por volumen o fórmula.

---

## 8. Facturación y cobros (Order-to-Cash II)

- **Asiento de una factura de venta con IVA** (P21):
  | Debe | Haber |
  |---|---|
  | **430 Clientes → total** (1.210) | 700 Ventas → base (1.000) |
  | | 477 IVA repercutido → cuota (210) |
  ✅ "En el **debe** de la cuenta de **clientes**". Truco: el cliente te *debe* el total.
- **Anticipo** (P40): **factura de anticipo**, que se descuenta sola de la factura final. ❌ nota de crédito, segunda factura por el total.
- **Devolución sobre una factura publicada** (P2): **factura rectificativa (abono / credit note)**. Una factura publicada no se puede borrar ni editar.
- Política de facturación (en el producto): lo **pedido** (servicios) vs. lo **entregado** (almacenables).
- La factura nace en **Borrador**. Estados: Borrador → Publicada → En proceso de pago → Pagada (conciliada).
- Conciliación bancaria = casar el extracto del banco con los cobros y pagos.

---

## 9. Compras (Procure-to-Pay)

- **Confirmar un PO de almacenables** (P4): genera una **recepción de almacén (de tipo entrada, IN)**. En ventas sería un albarán de salida (OUT).
- **Política de facturación de compras del producto** (P35): decide si se factura lo **pedido** o lo **recibido**. ❌ término de pago, método de valoración.
- **Comparar precio y plazo de varios proveedores** (P30): **RFQ alternativas vinculadas + comparativa de líneas**.
- **3-way matching** (P32): compara **orden de compra + albarán de recepción + factura del proveedor**. Solo se paga si cuadran los tres.
- **Backorder** (P42): de 100 se reciben 80 → queda **un albarán por las 20 que faltan, vinculado al pedido original**. ❌ un pedido nuevo por 100, una devolución.
- **KPI de retrasos** (P41): **desviación media respecto al plazo de entrega (lead time)**. ❌ coste medio, volumen comprado.
- RFQ y PO son el mismo modelo (`purchase.order`). Factura de proveedor = `account.move` de tipo `in_invoice`. Discrepancia → nota de crédito.

---

## 10. 🆕 Inventario y almacén (no está en tus apuntes de las sesiones 1–9)

> Las respuestas correctas salen del PDF de preguntas. Las explicaciones son el funcionamiento estándar de Odoo; si la sesión 10 tiene diapositivas, contrástalo con ellas.

- **Tipos de transferencia** (P14):
  | Tipo | Cuándo |
  |---|---|
  | Recepción (IN) | Entra mercancía del proveedor |
  | Entrega (OUT) | Sale mercancía hacia el cliente |
  | **Transferencia interna (INT)** | **Se mueve de una ubicación a otra dentro del almacén** (de estantería a estantería) |
  | Desguace / merma (*scrap*) | Producto roto o perdido que se da de baja |
- **Regla de entrada (*putaway*)** (P27): **envía lo que acaba de llegar a una ubicación concreta** según el producto o su **categoría** (categoría X → zona A). ❌ FEFO (es de *salida*), regla de stock mínimo.
- **Estrategias de salida y valoración** (P43):
  - **FIFO**: sale primero lo que entró primero.
  - **LIFO**: sale primero lo último que entró.
  - **FEFO** (*First Expired, First Out*): **sale primero el lote que caduca antes** → alimentación, farmacia.
  - **AVCO**: coste **medio** (es un método de *valoración*, no de salida).
- **Reabastecimiento:**
  - **Regla de stock mínimo** (*reordering rule*, mín / máx / múltiplo): salta cuando el **stock pronosticado baja del mínimo** y pide **hasta llegar al máximo** (P51: 20 − 2 = 18).
  - **MTO (*Make To Order*)** (P19): lo **dispara un pedido de cliente confirmado**, no el nivel de stock. ❌ "el descenso del stock por debajo del mínimo" es la regla de mínimo.
- Recepción incompleta → backorder (ver 9).

---

## 11. Chuleta final (repasar justo antes del examen)

| Si te preguntan… | Responde… |
|---|---|
| Fuente única de verdad | Registrar una vez y reutilizar |
| Multinacional, multisociedad | Tier 1 |
| Sector concreto preconfigurado | ERP vertical |
| Comprar servidores | CapEx |
| Atadura al proveedor | Vendor lock-in (migración cara) |
| 3 capas | Navegador / servidor Odoo / PostgreSQL |
| Python ↔ tablas | ORM |
| Muchos pedidos → un cliente | Many2one (en el pedido) |
| Probar con copia de la BD real (Odoo.sh) | Staging |
| Probar un cambio en general | Sandbox |
| Backup completo | Volcado SQL + filestore |
| Cuándo hacer backup | **Antes** del cambio |
| Limitar qué registros ve un usuario | `ir.rule` |
| Comprobar un perfil | Entrar como ese usuario en otra ventana |
| Quitar duplicados y unificar formatos | Transformación (ETL) |
| Reimportar sin duplicar | External ID |
| Cabecera no reconocida | Mapeo manual |
| Faltan las categorías | Importarlas primero |
| Contactos unificados | `res.partner` |
| Variante | `product.product` |
| ¿Puede decidir la compra? | Authority (BANT) |
| Llamada con fecha límite | Actividad programada (chatter) |
| "Precio elevado" repetido | Informe de motivos de pérdida |
| Fin del O2C | Cobro + efecto financiero |
| Total de una factura de venta | Debe de clientes (430) |
| Importe cobrado al inicio | Factura de anticipo |
| Corregir una factura publicada | Factura rectificativa |
| Confirmar una compra de almacenables | Recepción (IN) |
| ¿Pedido o recibido? | Política de facturación de compras del producto |
| PO + recepción + factura | 3-way matching |
| Recibido 80 de 100 | Backorder de 20 vinculado al pedido |
| Comparar proveedores | RFQ alternativas + comparativa de líneas |
| Retrasos de proveedores | Desviación media del plazo de entrega |
| Estantería → estantería | Transferencia interna |
| Entrada a zona según categoría | Putaway |
| Caduca antes, sale antes | FEFO |
| Lo dispara un pedido de cliente | MTO |
