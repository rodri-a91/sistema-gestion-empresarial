# Apuntes — Sistemas de Gestión Empresarial (SGE) · 2º DAM

> Apuntes elaborados a partir de las diapositivas del profesor (sesiones 1–9).
> Leyenda: **⭐ = concepto clave / probable pregunta de examen** · **🎯 [P12] = una pregunta de ejemplo del profesor cae sobre toda esa sección** · <mark>texto en amarillo</mark> *(P12)* = **frase concreta que es la respuesta** de esa pregunta (número de pregunta del PDF `SGE_preguntas_test_respuestas.pdf`).
> Resumen orientado al test (respuestas y distractores): `Apuntes-SGE-examen.md`.

---

## Índice
1. [Sesión 1 — Informática de gestión y necesidad del ERP](#sesión-1--la-informática-de-gestión-y-la-necesidad-de-los-sistemas-erp)
2. [Sesión 2 — Mercado ERP: arquitectura, licencias y despliegue](#sesión-2--el-mercado-de-los-erp-arquitectura-licencias-y-despliegue)
3. [Sesión 3 — Arquitectura técnica, capa de datos e instalación](#sesión-3--arquitectura-técnica-del-erp-capa-de-datos-y-modalidades-de-instalación)
4. [Sesión 4 — Puesta en marcha de Odoo Education Cloud](#sesión-4--aprovisionamiento-y-puesta-en-marcha-del-entorno-odoo-education-cloud)
5. [Sesión 5 — Arquitectura funcional: sandbox, módulos y seguridad](#sesión-5--arquitectura-funcional-de-la-solución-del-código-al-negocio)
6. [Sesión 6 — Datos maestros e importación (ETL)](#sesión-6--arquitectura-de-datos-maestros-e-importación-inicial-etl-y-calidad-del-dato)
7. [Sesión 7 — CRM y ventas (Order-to-Cash I)](#sesión-7--ciclo-comercial-i-crm-y-gestión-estratégica-de-ventas-order-to-cash)
8. [Sesión 8 — Facturación, cobros y conciliación (Order-to-Cash II)](#sesión-8--ciclo-comercial-ii-facturación-cobros-y-conciliación-financiera)
9. [Sesión 9 — Compras (Procure-to-Pay)](#sesión-9--cadena-de-suministro-i-gestión-estratégica-del-aprovisionamiento-procure-to-pay)
10. [Sesión 10 — Inventario y almacén 🆕](#sesión-10--inventario-y-almacén--sin-diapositivas-en-esta-carpeta)
11. [Repaso final: comparativas, glosario y preguntas](#-repaso-final-comparativas-y-glosario)

---

## Sesión 1 — La informática de gestión y la necesidad de los sistemas ERP

### 1.1 Evolución de las TIC en la empresa
- **Orígenes tecnológicos:** la informática nació para resolver *cuellos de botella empresariales* antes de llegar al consumidor general.
- **Adopción masiva:** se pasa de máquinas de cálculo mecánico a **Sistemas de Información (SI)** complejos.
- **Objetivo histórico:** apoyo total a la gestión técnica y administrativa para competir en mercados globales.

### 1.2 Cambio de paradigma: de operarios a estrategas ⭐
| Rol operativo (antes) | Rol estratégico (ahora) |
|---|---|
| **Automatización rutinaria** | **Inteligencia de negocio** |
| Preocupación exclusiva por cuestiones técnicas | Los sistemas afectan a las decisiones directivas |
| Control de inventarios básicos | <mark>**Planificación y proyección de la producción**</mark> *(P16)* |
| Cálculo matemático de nóminas | Generación de nuevos modelos de negocio |
| El software es una simple herramienta de trabajo | El software es un **factor competitivo fundamental** |

### 1.3 Etapas históricas ⭐
**Años 60–70: el primer "algoritmo" empresarial**
- **Software contable:** las primeras aplicaciones empresariales fueron de contabilidad → inicio de los sistemas de gestión.
- **Lógica rígida:** las normas contables son leyes fijadas por los gobiernos; al ser reglas matemáticas estrictas, fueron el primer proceso fácil de informatizar.
- **Primeras integraciones:** surge la necesidad de vincular la contabilidad con la gestión administrativa (facturas, cobros y pagos) para aumentar la productividad.

**Años 80: modelando el mundo físico** (cada capa se apoya en la anterior)
1. **ICS** (*Inventory Control Systems*): control de stock, consumos y valoración de inventario en el almacén.
2. **MRP** (*Material Requirements Planning*): añade la planificación mediante el **Programa Maestro de Producción (PMP)** y las **listas de materiales (BOM)**.
3. **MRP II** (*Manufacturing Resources Planning*): integra los recursos y capacidades de fabricación: tiempo, maquinaria y restricciones del taller.

> Truco para recordar: ICS → MRP → MRP II → ERP (cada paso integra más áreas de la empresa).

### 1.4 El problema: las "islas de información" ⭐
Sistemas de información **fragmentados**, que operan como **silos independientes sin un lenguaje común** (Marketing, Ventas, Almacén y Contabilidad cada uno con su propia BD).

**Coste operativo de la desconexión:**
- **Duplicidad de datos:** varios departamentos introducen los mismos datos repetidamente, en formatos y sistemas distintos.
- **Incoherencia:** p. ej. Ventas registra un stock de 10 unidades y Almacén de 2. ¿Quién tiene razón?
- **Errores humanos:** la transferencia manual de datos exige adaptaciones constantes y genera fallos críticos e indetectables.
- **Pérdida de tiempo:** ineficiencias y cuellos de botella por la necesidad de conciliar la información cruzada.

### 1.5 La información como activo estratégico
La información debe ser: **verificada y exacta**, **en tiempo real**, **centralizada y accesible**.
> "Las decisiones empresariales, ya sea en una PYME o en una multinacional, solo son tan buenas como la base de datos técnica en la que se apoyan."

### 1.6 ¿Qué es un ERP? ⭐
**ERP = *Enterprise Resource Planning*** (Planificación de Recursos Empresariales).

**Definición:** *sistema de información integrado de gestión empresarial que centraliza, automatiza y orquesta todos los procesos operativos y flujos de información de una compañía.*

Todos los módulos (Compras, Logística, Producción, Ventas, Finanzas, RR. HH.) comparten **una BBDD central**.

### 1.7 El pilar fundamental: el "Dato Único" (SSOT) ⭐
**SSOT = *Single Source of Truth*** (fuente única de verdad): <mark>el dato se introduce **una sola vez** y está disponible en ese mismo instante para toda la empresa</mark> *(P9)*, eliminando redundancias y sincronizaciones nocturnas.

Ejemplo: una *nueva venta* (un solo input) →
- Inventario: descuenta stock.
- Contabilidad: genera el apunte.
- Envíos: prepara el albarán.

### 1.8 Flujo de datos integrado (ciclo de compra)
Proveedor → Pedido de compra → **Recepción (almacén)** → Factura de proveedor → Pago → Apunte contable automático.
> Una acción física (recibir mercancía) desencadena al instante transacciones financieras y logísticas en el núcleo de la base de datos.

### 1.9 Arquitectura técnica: tablas maestras vs. dinámicas ⭐
| Tablas maestras (estáticas) | Tablas dinámicas (transaccionales) |
|---|---|
| Entidades de negocio fundamentales | Operaciones del día a día |
| Requieren parametrización jerárquica inicial | Alto volumen de inserciones |
| Ej.: Clientes, Artículos, <mark>**Proveedores**</mark> *(P20)*, Centros de trabajo | Ej.: Pedidos, Albaranes, Facturas, Asientos contables |
| | Maximizan la eficiencia leyendo datos de las maestras |

### 1.10 Trazabilidad, navegabilidad y auditoría
Cadena relacional: <mark>**Cliente ← Pedido ← Albarán ← Factura** (enlazados con PK/FK)</mark> *(P44)*.
- **Navegabilidad relacional:** capacidad técnica de moverse entre tablas muy relacionadas (p. ej. en PostgreSQL) rastreando el ciclo de vida del negocio.
- **Auditoría de datos:** <mark>registro inmutable y control estricto de **quién** hizo **qué** modificación, **cuándo**</mark> *(P50)* y **desde qué IP**.

### 1.11 Retorno de inversión (ROI) del ERP
- **Productividad:** automatización drástica de tareas rutinarias y eliminación de procesos manuales duplicados.
- **Eficiencia operativa:** información centralizada, *workflows* instantáneos, transición a la oficina sin papel.
- **Control y seguridad:** decisiones gerenciales basadas en datos reales, auditados y exactos mediante herramientas de *Business Intelligence*.

### 1.12 Mapa de cobertura: Front Office vs. Back Office ⭐
- **Front Office (gestión externa):** cara al cliente, la interfaz con el mundo → Ventas, Marketing, Atención al cliente, E-commerce, **TPV** (*Point of Sale*).
- **Back Office (gestión interna):** detrás del escenario, el motor operativo → <mark>Contabilidad, Finanzas, Compras</mark> *(P11)*, Almacén, RR. HH., Producción.

### 1.13 Casos de éxito
| | Real Betis Balompié (deporte) | Corporación RTVE (medios) |
|---|---|---|
| Reto | Sustituir ContaPlus por un sistema de control financiero total | *Facility management* de todos sus inmuebles (FAMA AFM) |
| Solución | Ciclo completo de compras/ventas | Modelo *cloud* (SaaS) |
| Integración / características | API conectada a la web corporativa y al software de LaLiga; implantación en solo 1 mes | Geolocalización de centros y trazabilidad de actividades; conexión total con el núcleo SAP corporativo |

### 1.14 Tendencia actual: convergencia ERP + CRM
- **ERP:** gestión operativa y procesos internos.
- **CRM:** inteligencia de negocio y relaciones con clientes.
- **Plataforma unificada:** el cliente se sitúa en el centro del ecosistema del dato; los sistemas separados desaparecen en favor de plataformas holísticas.

### 1.15 Odoo: arquitectura ⭐
| Capa | Tecnología | Detalle |
|---|---|---|
| Frontend | Cliente web moderno | Accesible desde el navegador |
| Backend | **Python** | Lógica de negocio en el servidor |
| Estructura | **Arquitectura modular** | Se instalan apps (Sales, Inventory, Accounting) según el modelo de negocio |
| Base de datos | **PostgreSQL** | Mapeo **ORM**: `Many2one` → *Foreign Key*; `Char` → `VARCHAR` |

### 1.16 Ideas clave de la sesión
1. La información centralizada (SSOT) es el motor innegociable de la empresa moderna.
2. El software ya no solo asiste operativamente: define la estrategia del negocio.
3. La arquitectura relacional y modular permite escalar desde una PYME hasta una multinacional.

---

## Sesión 2 — El mercado de los ERP: arquitectura, licencias y despliegue
*De la estrategia empresarial a la infraestructura técnica.*

### 2.1 Segmentación del mercado por *tiers* ⭐
| Tier | Público | Enfoque |
|---|---|---|
| <mark>**Tier 1** (Multinacional / *Enterprise*)</mark> *(P5)* | Grandes corporaciones financieras o industriales | <mark>Máxima complejidad, multisociedad global, altísimos volúmenes de transacciones</mark> *(P5)* |
| **Tier 2** (*Mid-Market*) | Empresas medianas con procesos estructurados | Equilibrio entre estandarización y personalización |
| **Tier 3** (PYMEs / pequeña empresa) | Negocios en crecimiento | Agilidad, implantación rápida, bajo coste de entrada, diseño modular muy adaptable |

### 2.2 Líderes del mercado (cuadrante tamaño de empresa × flexibilidad)
| | Sistema rígido / cerrado | Ecosistema abierto |
|---|---|---|
| **Gran empresa** | **SAP S/4HANA** — el gigante tradicional | **Microsoft Dynamics 365** — integración corporativa |
| **PYME** | **Sage / Oracle NetSuite** — enfoque tradicional | **Odoo ERP** — el disruptor *open source* |

### 2.3 Arquitectura funcional: ERP horizontal vs. vertical ⭐
| ERP horizontal (propósito general) | ERP vertical (especializado / sectorial) |
|---|---|
| <mark>Funciones troncales comunes a empresas de sectores distintos</mark> *(P54)* (Contabilidad, RR. HH., Ventas) | <mark>Preconfigurado para las normativas y procesos de un nicho (p. ej. sanidad, **construcción**)</mark> *(P47)* |
| Se añaden o quitan módulos según necesidad (**sistema modular**) | Menos flexible fuera de su especialidad… |
| Requiere más personalización para procesos muy específicos | …pero implantación más rápida en su sector |

### 2.4 Modelos de licenciamiento: el ADN del software ⭐
| Software *open source* | Software propietario |
|---|---|
| Acceso total al código fuente | Código cerrado, protegido por propiedad intelectual |
| Permite <mark>**revisar (auditar) y modificar el código** conforme a la licencia</mark> *(P18)*, y redistribuirlo | El cliente compra el **derecho de uso (licencia)**, no la propiedad del sistema |
| Impulsado por la revisión técnica de la comunidad | Dependencia absoluta del *roadmap* del fabricante |

### 2.5 Implicaciones estratégicas del licenciamiento ⭐
- **Vendor lock-in (atadura al proveedor):**
  - <mark>Dificultad técnica y altísimo coste económico para migrar a otro sistema</mark> *(P29)*.
  - El fabricante dicta las subidas de precio y el fin del soporte (**obsolescencia forzada**).
- **Soberanía tecnológica:**
  - Control total sobre dónde residen los datos y cómo se procesan.
  - Libertad para contratar a cualquier *partner* integrador o desarrollar internamente sin pedir permiso.

### 2.6 El modelo *Open-Core* de Odoo ⭐
- **Núcleo: Odoo Community (licencia LGPLv3)** → motor principal, arquitectura base y módulos fundamentales, **gratuitos y de código abierto**. Los desarrolladores pueden modificar y distribuir sin restricciones abusivas.
- **Capa exterior: Odoo Enterprise (comercial)** → software comercial que **se ejecuta sobre Community**. Añade módulos avanzados (contabilidad completa, automatización con IA, app móvil) y soporte oficial del fabricante.

**Matriz Community vs. Enterprise**
| Característica | Community | Enterprise |
|---|---|---|
| Acceso al código fuente | Sí | Sí (también accesible para el cliente) |
| Coste de licencia | 0 € | Pago por usuario/mes |
| Soporte de actualizaciones (*upgrades*) | A cargo del usuario | Incluido por Odoo |
| Contabilidad completa | Parcial (básico / facturación) | Sí (conciliación bancaria, IA) |
| Alojamiento Odoo.sh / SaaS | No | Sí |
| App móvil nativa | No | Sí |

### 2.7 Modalidades de despliegue: ¿dónde vive el software? ⭐
La decisión de despliegue define **quién asume la responsabilidad** de la seguridad, el mantenimiento del hardware, la refrigeración y la disponibilidad. Tres opciones: **On-Premise → Híbrido → Cloud / SaaS**.

| | On-Premise (infraestructura local) | Cloud / SaaS |
|---|---|---|
| Modelo económico | <mark>**CapEx** (gasto de capital): gran inversión inicial en servidores</mark> *(P3)*, licencias perpetuas e instalaciones | **OpEx** (gasto operativo): se pasa de comprar activos a alquilar servicios; coste recurrente y predecible |
| Ventajas | Custodia absoluta y física de los datos (máxima seguridad o restricciones legales); acceso *offline* garantizado en la red local | Cero inversión en hardware (*hardware-less*); escalabilidad inmediata ("cuestión de clics"); actualizaciones y parches gestionados por el proveedor |
| Inconvenientes | Mantenimiento, copias de seguridad y seguridad perimetral recaen 100 % en el equipo de TI interno; riesgo de obsolescencia del hardware | Dependencia crítica de Internet; suscripción perpetua: si dejas de pagar, pierdes el acceso |

> Regla mnemotécnica: **CapEx = Comprar** (capital), **OpEx = alquilar** (operativo).

### 2.8 Ecosistema de alojamiento de Odoo ⭐
| Odoo Online | Odoo.sh | Self-hosted / Docker Compose |
|---|---|---|
| **SaaS puro** | **PaaS** (plataforma como servicio) | **IaaS / On-Premise** |
| Alojamiento gestionado por Odoo | Infraestructura *cloud* gestionada, orientada a desarrolladores | Control técnico absoluto: tú gestionas el contenedor, la BD PostgreSQL y el servidor *proxy* |
| Ideal para uso estándar: **no permite módulos personalizados** de terceros | Repos Git integrados, CI/CD, ramas de prueba y módulos personalizados | **Modalidad principal de las prácticas en DAM** |

### 2.9 Factores clave para seleccionar un ERP (consultoría)
1. **Encaje funcional (*business fit*):** ¿cubre los procesos internos sin reescribir el código desde cero?
2. **Usabilidad (UX):** la mejor arquitectura fracasa si los empleados rechazan la interfaz; un SGE debe mejorar la eficiencia, no entorpecerla.
3. **Escalabilidad técnica y comercial:** ¿soportará el doble de transacciones, nuevos idiomas y divisas cuando la empresa crezca en 5 años?

### 2.10 Coste Total de Propiedad (TCO) y la regla del iceberg ⭐
- **TCO (*Total Cost of Ownership*):** lo que la empresa realmente paga durante **todo el ciclo de vida del ERP (normalmente 5–7 años)**, no solo el precio de compra.
- Lo que se ve en el presupuesto inicial **rara vez supera el 20 %** del coste real.
- Visible (punta del iceberg): licencias de software, hardware base.
- Oculto (bajo el agua): consultoría e implantación, migración de datos, formación del personal, mantenimiento anual, pérdida de productividad inicial.

| Costes directos (el gasto evidente) | Costes indirectos (el verdadero desafío) |
|---|---|
| Licencias (propietario) o suscripciones (SaaS) | Parametrización y desarrollo de módulos a medida |
| Servidores, redes y bases de datos | Consultoría y reingeniería de procesos |
| | **Coste de oportunidad:** horas que los empleados dedican a aprender el sistema en lugar de producir |

### 2.11 Gestión de riesgos: el factor humano
> "El **60 %** de las implantaciones de ERP sufren retrasos o sobrecostes. Rara vez es por fallos en el código."
- **Origen del riesgo:** falta de formación y miedo a lo desconocido; los empleados temen que el ERP automatice sus puestos o saque a la luz ineficiencias.
- **Mitigación:** la resistencia al cambio se vence con **comunicación temprana**, <mark>participación de los **usuarios clave (*key users*)** en la fase de pruebas y **planes de formación continua**</mark> *(P52)*.

### 2.12 Caso práctico: PYME de distribución (50 empleados)
- **Problema:** islas de información → CRM en la nube (Ventas), contabilidad en Excel y almacén en papel. Sufren roturas de stock. Necesitan integrar procesos y garantizar el Dato Único con presupuesto inicial limitado.
- **Solución propuesta:**
  - *Software:* **Odoo Enterprise** (para tener la contabilidad completa).
  - *Despliegue:* **Odoo.sh** (OpEx: evita comprar servidores, pero permite al equipo desarrollar *addons* a medida para el almacén).

### 2.13 Síntesis: la lente del arquitecto ⭐
Una estrategia ERP exitosa equilibra **tres fuerzas**:
1. **Encaje de mercado** (funcionalidad / horizontal vs. vertical).
2. **Licenciamiento** (soberanía vs. soporte / *lock-in*).
3. **Despliegue** (infraestructura / CapEx vs. OpEx).

---

## Sesión 3 — Arquitectura técnica del ERP, capa de datos y modalidades de instalación

### 3.1 El estándar moderno: modelo cliente-servidor multicapa ⭐
Frente al **software "espagueti" monolítico** (todo mezclado en un bloque), se separa en capas:
- **Cliente:** pide información y renderiza la interfaz.
- **Servidor (lógica):** procesa las reglas de negocio y la seguridad.
- **Servidor (datos):** persiste la información y asegura su **integridad transaccional**.

### 3.2 Arquitectura de 3 capas en Odoo ⭐ 🎯 **[P37]**
| Capa | Nombre | En Odoo |
|---|---|---|
| 1 | **Presentación (frontend)** | Navegador web / cliente **SPA** |
| 2 | **Aplicación y negocio (backend)** | Servidor Odoo (motor central, Python) |
| 3 | **Datos (SGBD)** | Base de datos relacional **PostgreSQL** |

#### Capa 1 — Presentación: el cliente web SPA
> **SPA (*Single Page Application*):** aplicación web que carga una sola página y va actualizando partes de ella sin recargarla entera (como Gmail o una app de React).
- **Tecnologías base:** HTML5, SCSS y JavaScript moderno.
- **Motor reactivo:** framework **OWL (*Odoo Web Library*)**, motor de componentes inspirado en **React y Vue**. Funciona sin recargar la página.
- **Comunicación:** peticiones **asíncronas** vía HTTP con el protocolo **JSON-RPC** hacia el backend.
- Se accede por defecto en `http://localhost:8069/web`.

#### Capa 2 — Negocio: arquitectura modular en Python
- **Cerebro del sistema:** desarrollado íntegramente en **Python**; contiene los **controladores web** y los **modelos de negocio**.
- **Todo son *addons*:** arquitectura estrictamente modular (Ventas, Compras, Inventario, Contabilidad… alrededor del servidor). **Si un módulo falla, el núcleo del ERP sigue intacto.**
- **Capa de seguridad:** validación estricta de permisos, **listas de control de acceso (ACLs)** y **reglas de registro (*Record Rules*)**.

#### Capa 3 — Datos: PostgreSQL y aislamiento *multi-tenant*
- **Datos estructurales:** las tablas maestras (Clientes, Productos) son estáticas y definen el núcleo del negocio.
- **Operaciones diarias:** las tablas transaccionales (Pedidos, Facturas) son dinámicas y referencian constantemente a las maestras.
- **Aislamiento estricto (*multi-tenant*):** cada empresa opera en **una base de datos hermética**, garantizando privacidad absoluta.

> **Multi-tenant** ("multi-inquilino"): un mismo sistema sirve a varios clientes (empresas), pero los datos de cada uno están separados. En Odoo, cada empresa = una BD propia.

### 3.3 El motor ORM (*Object-Relational Mapping*) ⭐
<mark>El ORM traduce **clases Python ↔ tablas PostgreSQL**</mark> *(P8)*. Ejemplo: `class Course(models.Model)` → tabla con columnas `id`, `create_date`, `name`…
- **Abstracción total:** traduce automáticamente las clases Python a esquemas y tablas de PostgreSQL.
- **Sin SQL manual:** el desarrollador trabaja con objetos, p. ej. `self.env['model'].search(...)`.
- **Beneficios integrados:** creación dinámica de esquemas, **protección nativa contra inyección SQL** y caché de alto rendimiento.

> Relación con lo que ya conoces: es la misma idea que JPA/Hibernate en Java — en vez de escribir `SELECT`/`INSERT` con JDBC, manipulas objetos y el ORM genera el SQL.

### 3.4 El viaje del dato: anatomía de una transacción ⭐
1. **Acción** (usuario / SPA): clic en "Confirmar pedido".
2. **Petición** (controlador HTTP): *payload* **JSON-RPC**.
3. **Lógica** (motor ORM): Python verifica permisos y ejecuta la regla de negocio.
4. **Persistencia** (PostgreSQL): traducción a sentencia SQL `UPDATE` / `INSERT`.
5. **Renderizado:** OWL actualiza la vista web de forma reactiva.

### 3.5 Modelado relacional entre entidades en Odoo ⭐
| Tipo de campo | Cardinalidad | Ejemplo | Qué pasa en la BD |
|---|---|---|---|
| <mark>**Many2one**</mark> *(P34)* | N:1 | <mark>Muchos pedidos → un cliente (se declara en el pedido)</mark> *(P34)* | Crea una **clave foránea física** en SQL |
| **One2many** | 1:N | Un cliente ve todos sus pedidos | Relación **virtual inversa**: no crea columna extra (se apoya en el Many2one del otro lado) |
| **Many2many** | N:M | Contactos ↔ etiquetas | El ORM genera una **tabla intermedia de unión** de forma transparente |

### 3.6 Infraestructura física vs. cloud (repaso de la sesión 2)
- **On-Premise → CapEx:** inversión inicial en servidores físicos, licencias y cableado. **Responsabilidad IT total:** energía, refrigeración, seguridad física perimetral y respaldos manuales.
- **Cloud → OpEx:** pago mensual por suscripción o uso. **Responsabilidad delegada:** alta escalabilidad y mantenimiento del hardware externalizado.

### 3.7 Las 3 modalidades de despliegue de Odoo ⭐
**Opción 1 — Odoo Online (SaaS, *Software as a Service*)**: infraestructura 100 % administrada por Odoo.
- Ventajas: puesta en marcha inmediata, cero mantenimiento de servidores, *backups* automáticos, migraciones de versión gratuitas.
- **Límite técnico:** no hay acceso al servidor; **no se pueden instalar módulos con código Python personalizado** de terceros. La personalización es solo **No-Code** (vía **Odoo Studio**) o mediante *addons* oficiales.

**Opción 2 — Odoo.sh (PaaS, *Platform as a Service*)**: plataforma *cloud* para desarrollo y despliegue continuo.
- Integración nativa con **GitHub** → entornos **Dev** (probar *commits*) → <mark>**Staging** (copia exacta de la BD para validar integraciones reales)</mark> *(P38)* → **Producción** (entorno en vivo).
- **Ventaja competitiva:** permite código Python y XML personalizado sin administrar hardware.

**Opción 3 — Self-hosted / Docker (On-Premise o VPS propio)**: control absoluto de la infraestructura.
- **El motor:** <mark>orquestación con **Docker Compose**, contenedores aislados para `odoo`</mark> *(P28)* (puerto **8069**) <mark>y `postgres`</mark> *(P28)*.
```yaml
services:
  odoo:
    image: odoo:18.0
    ports: ['8069:8069']
  db:
    image: postgres:16
    environment:
      POSTGRES_USER: odoo
```
  Se levanta con `docker-compose up -d`.
- **El reto IT:** <mark>la empresa asume el 100 % de la responsabilidad</mark> *(P28)*: balanceadores de carga, certificados SSL, seguridad perimetral y políticas de *backup*.

### 3.8 Matriz de decisión para el despliegue ⭐
| | SaaS (Online) | PaaS (Odoo.sh) | Self-hosted (Docker) |
|---|---|---|---|
| Mantenimiento de servidor | Ninguno (0 %) | Parcial (10 %) | Total (100 %) |
| Admite código Python propio | ❌ No (solo Studio) | ✅ Sí (GitHub) | ✅ Sí (acceso total) |
| Velocidad de despliegue | Inmediata | Rápida | Lenta / depende de IT |
| Perfil recomendado | Usuario de negocio | Desarrollador ERP | SysAdmin / DevOps |

### 3.9 Entorno práctico de clase: programa Odoo Education
- **Decisión para el aula:** se trabaja en **SaaS (Odoo Online)**.
- **Recurso:** BD gratuitas en la nube de Odoo durante todo el curso con acceso completo a las apps **Enterprise**.
- **Motivo:** eliminar la fricción técnica y de infraestructura en esta primera fase.
- **Por qué SaaS:** agilidad inmediata (sin pelearse con puertos o dependencias), experiencia real de consultor (el mismo entorno que miles de PYMEs) y foco en los procesos de negocio (dominar compras, ventas y stock antes de tocar código).

> ⚠️ Ojo: en la sesión 2 la diapositiva decía que Self-hosted/Docker era la "modalidad principal para prácticas técnicas en DAM", y aquí que en clase se usa SaaS. No es contradictorio: SaaS para la **fase funcional** inicial; Docker para la parte técnica (desarrollo).

### 3.10 Síntesis de la sesión
- **Arquitectura:** 3 capas segregadas (cliente web, lógica Python, BD PostgreSQL).
- **ORM:** abstracción que convierte objetos en consultas SQL seguras y eficientes.
- **Infraestructura:** 3 vías según madurez IT: SaaS (Online), PaaS (Odoo.sh), On-Premise (Docker).
- **Estrategia de aula:** SaaS educativo para centrarse al 100 % en el dominio funcional de los procesos.

---

## Sesión 4 — Aprovisionamiento y puesta en marcha del entorno Odoo Education Cloud
*Sesión más práctica/organizativa. Cierra la UD 1 (conceptos, mercado y licencias) y abre la UD 2 (infraestructura y aprovisionamiento en la nube).*

### 4.1 Cambio de paradigma metodológico
- **El estudiante como administrador del sistema:** cada alumno asume el rol de <mark>**responsable técnico (CTO) de una PYME simulada**</mark> *(P6)*.
- Necesidad de una plataforma real accesible desde el centro y desde casa.

**Inconvenientes de los métodos tradicionales en el aula:**
- BD de prueba comerciales: **caducan a los 15 días** con pérdida del trabajo.
- Instalaciones locales pesadas: consumo masivo de RAM/CPU y fallos de reconfiguración.

**Solución → Odoo Education Program:** instancias **Enterprise** en la nube, **gratuitas y renovables, de 24 meses**.

### 4.2 Odoo Education Program ⭐
- **Iniciativa académica global:** convenio oficial entre **Odoo SA** y centros de FP y universidades; más de **52.000 BD educativas** al año en todo el mundo.
- **Acceso completo a la suite Enterprise:** todos los módulos oficiales (Ventas, Compras, Stock, Contabilidad, CRM…) y acceso ilimitado a **Odoo Studio** (personalización *low-code*).
- **Licenciamiento académico:**
  - **24 meses sin coste**, vinculado a la condición de estudiante.
  - **Renovable** para cubrir todo el ciclo de DAM.
- **Uso exclusivo docente y de simulación:** **prohibido** usarlo para actividad comercial o empresarial real.

### 4.3 Control de inactividad de la nube ⭐
- **Obligatorio al menos 1 acceso en los primeros 3 meses.**
- Controles de actividad periódicos a los **6, 12 y 21 meses** para mantener la vigencia.
- **Prevención de borrado automático:** las instancias inactivas sin accesos registrados **son purgadas** por los servidores de Odoo.

### 4.4 Arquitectura de alojamiento (SaaS)
- <mark>Servidores administrados **24/7** por el equipo de infraestructura de Odoo</mark> *(P24)*.
- <mark>Copias de seguridad automáticas</mark> *(P24)* y actualizaciones de seguridad transparentes.
- **Accesibilidad universal:** desde cualquier navegador, sin VPN ni software cliente.

### 4.5 Taller: creación del entorno Odoo Online
**Pasos:**
1. Ir a la URL oficial de registro: `https://www.odoo.com/es_ES/education/odoo-online`.
2. Elegir la primera app a instalar (p. ej. Ventas o CRM).
3. Confirmar para iniciar el asistente de creación.

**Campos obligatorios del formulario:**
- **Nombre y apellidos:** datos reales.
- **Correo:** obligatoriamente el **correo corporativo del centro**.
- **Nombre de la empresa:** convención `edu-[nombrealumno]-ceu-sge-[nombreempresa]`.

**Configuración regional:** País **España** (⭐ carga automáticamente el **Plan General Contable – PGC**) e idioma español.

**Activación:** bandeja del correo corporativo → mensaje de bienvenida de Odoo → <mark>**enlace de activación** y contraseña de administración</mark> *(P33)*.

**Acceso web:** URL asignada `https://[nombre-empresa].odoo.com`. El **usuario administrador** tiene permisos totales de configuración, instalación de apps y seguridad.

### 4.6 Gamificación: Scale-Up! (*Game-Based Learning*)
- **Scale-Up!:** simulación de negocios oficial de Odoo para aprender gestión empresarial. Tomas decisiones como un emprendedor que hace crecer su empresa, aplicando la teoría directamente sobre la BD de Odoo.
- **7 bloques:** Buy & Sell, Services, Store, Manufacture, Barcodes, e-Commerce, Custom App.
- **Mecánica por tarjeta (3 pasos):** 1) leer el caso de negocio → 2) configurarlo y ejecutarlo en Odoo → 3) autoevaluarse con la solución del reverso.

### 4.7 Alta del docente (evaluación continua)
El profesor se da de alta como **administrador secundario** en la instancia del alumno:
**Ajustes → Usuarios y compañías → Crear usuario** → correo del docente + rol **Administrador**.

### 4.8 Resolución de problemas típicos ⭐
| Síntoma | Causa / solución |
|---|---|
| No llega el correo de activación | Revisar Spam / correo no deseado |
| La BD caduca en 3 horas | No se pulsó el enlace de confirmación |
| Moneda o impuestos incorrectos | Se eligió un país distinto de España |

### 4.9 Verificación y seguimiento
- **Verificación técnica:** comprobar respuesta del dominio `.odoo.com` desde la red del centro (p. ej. con `ping`).
- **Registro de actividad (*Chatter*):** inspeccionar los primeros registros de auditoría tras crear la empresa (empresa creada, docente asignado como administrador, primer inicio de sesión…).

> **Chatter:** el panel de mensajes/historial que aparece en los registros de Odoo; guarda quién hizo qué y cuándo (auditoría).

---

## Sesión 5 — Arquitectura funcional de la solución: del código al negocio
*4 bloques / *checkpoints*:* **1. El refugio** (entorno *sandbox* y estrategia de *backups*) → **2. La construcción** (mapeo, selección e instalación de la suite Enterprise) → **3. La fortaleza** (matriz de roles, segregación de funciones e inspección técnica) → **4. La prueba de fuego** (validación cruzada en modo incógnito).

### 5.1 Cambio de paradigma: del mantenimiento técnico a la estrategia de negocio
| Administrador IT / *Sysadmin* | Arquitecto ERP / Consultor |
|---|---|
| Centrado en infraestructura, redes y parches | Centrado en optimizar procesos, garantizar la calidad del dato y reflejar la estructura organizativa |
| Reacciona ante problemas técnicos | |
| **Objetivo:** mantener el servidor encendido | **Objetivo:** proteger los datos y catalizar la eficiencia operativa |
> "El ERP debe ser un motor de eficiencia, no un riesgo de fuga de información."

### 5.2 Estrategia de entornos: aislar el riesgo operativo ⭐ 🎯 **[P53]**
| Entorno de producción | Entorno *sandbox* |
|---|---|
| Datos reales | Réplica clónica aislada ("*safe zone*") |
| Cambiar la configuración aquí puede paralizar la facturación o alterar inventarios | Para probar flujos, parametrizar reglas y formar al personal sin impacto real |
| **Alto riesgo** | **Cero riesgo** |

**Taller — crear el *sandbox*:**
1. Ir al gestor de bases de datos: `/web/database/manager`.
2. Localizar la BD principal de la PYME.
3. Acción **Duplicate**.
4. Nombre: `edu-[alumno]-pyme-sandbox`.

### 5.3 Estrategia de copias de seguridad ⭐
**Cuándo hacer *backup* (hitos) — siempre ANTES del cambio:**
1. <mark>Antes de una **importación masiva de datos**</mark> *(P1)*.
2. Antes de **instalar aplicaciones complejas**.
3. <mark>Antes de **modificar la matriz de accesos**</mark> *(P1)*.

**Disaster Recovery:** un *dump* congela una versión estable; permite volver atrás al instante tras un error humano grave sin perder el progreso validado.

**Anatomía de un *backup* en Odoo SaaS (.zip):**
- **Volcado SQL (`dump.sql`):** esquema relacional, tablas, campos y registros (clientes, precios, facturas).
- **Almacén de archivos (*filestore*):** adjuntos, imágenes de productos, logotipos e informes PDF.
- ⭐ **Son inseparables:** <mark>para reconstruir fielmente la instancia hacen falta los dos (volcado SQL + *filestore*)</mark> *(P17)*.

**Taller — punto de restauración:**
- **Backup:** seleccionar instancia → *Backup* → formato **.zip (incluye *filestore*)**.
- **Restore:** subir el .zip → asignar un nombre de dominio nuevo → confirmar.

### 5.4 Del proceso de negocio a la infraestructura modular
| Necesidad de negocio | App de Odoo |
|---|---|
| Proceso comercial y fidelización | CRM y Ventas |
| Gestión de compras y suministros | Compras (*Purchase*) |
| Control de stock y logística | Inventario (*Stock*) |
| Contabilidad y finanzas | Facturación y Contabilidad |

### 5.5 Resolución de dependencias modulares ⭐
Cada módulo declara sus dependencias en su `__manifest__.py`. Ej.: instalar **Ventas** instala automáticamente Contactos, Invoicing y módulos base:
```python
'depends': ['base', 'account', 'contacts']
```
> La instalación funcional de una app **despliega automáticamente los esquemas de datos** que la soportan.

**Taller — instalar la suite:** menú Aplicaciones → vista de lista (selección múltiple) → seleccionar en lote Ventas, Compras, Inventario y Contabilidad → Activar → verificar los menús en el tablero.

### 5.6 Seguridad: Control de Acceso Basado en Roles (RBAC) ⭐
**Usuarios → roles departamentales → permisos de módulo.** No se dan permisos uno a uno a cada persona: se asigna un rol, y el rol tiene los permisos.

**Principio de mínimos privilegios:** cada usuario accede **solo a los datos necesarios** para su función. Previene accesos no autorizados y garantiza el cumplimiento del **RGPD**.

### 5.7 Segregación de Funciones (SoD, *Segregation of Duties*) ⭐
**Ningún usuario debe controlar todas las fases de un proceso crítico.** El sistema debe bloquear el fraude estructuralmente.
- Conflicto **Compras vs. Pagos:** quien aprueba un pedido de compra no debe autorizar el pago de la factura.
- Conflicto **Ventas vs. Almacén:** quien cierra una venta (comercial) no debe modificar el stock físico (operario).

**Taller — perfiles departamentales** (Ajustes → Usuarios y compañías → Usuarios), configurando nombre, correo e idioma:
- Comercial: `ventas-[alumno]@pyme.com`
- Admin de Compras: `compras-[alumno]@pyme.com`
- Operario de Almacén: `almacen-[alumno]@pyme.com`

### 5.8 Matriz de permisos de módulo ⭐
| Nivel de acceso | Visibilidad | Control |
|---|---|---|
| **Sin acceso** (*blank*) | Invisible | La app desaparece del menú |
| **Solo documentos propios** | Solo registros creados por el propio empleado | — |
| **Todos los documentos** | Transversal | Ve toda la información de su departamento |
| **Administrador / Manager** | Control total | Modifica registros y parametriza la app |

### 5.9 Modo desarrollador: la verdad técnica bajo la interfaz ⭐
Al activar el **modo desarrollador** se ven las tablas de seguridad reales:
- **`ir.model.access`:** control **CRUD** (*Create, Read, Write, Unlink*) **a nivel de modelo** (tabla entera). → las ACLs.
- **`ir.rule`:** <mark>**reglas de registro** (*record rules*): filtran **filas concretas**</mark> *(P36)* mediante **dominios** Python.
> Lo que marcas gráficamente en la web son, en realidad, **inserciones en tablas de seguridad del SGBD**.

> Para no confundirlos: `ir.model.access` = "¿puedes tocar esta **tabla**?"; `ir.rule` = "¿qué **registros** de esa tabla puedes ver?". (*Unlink* = borrar.)

### 5.10 Trazabilidad y auditoría: el *Chatter*
El sistema registra automáticamente **quién** modificó un permiso o creó un registro y **cuándo** (p. ej. "Admin modificó los permisos de Ventas para Comercial", "Comercial creó un nuevo presupuesto"). Es la garantía de evaluación y trazabilidad.

### 5.11 Verificación cruzada en modo incógnito 🎯 **[P26]**
1. Mantener la sesión de Admin (navegador principal, visibilidad total).
2. Abrir una ventana de incógnito.
3. Iniciar sesión como Comercial.
4. Validar restricciones: el Comercial ve Ventas y Contactos, pero **Compras y Contabilidad están bloqueados**.

### 5.12 Protocolo de *triage* de incidencias de acceso
| Problema | Acción |
|---|---|
| Error de permisos | Entrar como Admin y reajustar el grupo en la ficha del usuario |
| Pérdida de credenciales | Restablecer la contraseña desde el panel de usuarios |
| Fallo crítico / entorno roto | **Restaurar el dump (.zip) en el sandbox**: vuelta inmediata al punto de seguridad |

**Resultado final de la sesión (de abajo arriba):** entorno *sandbox* seguro (mitigación de riesgo) → suite modular desplegada (infraestructura de negocio) → matriz de seguridad y SoD (gobernanza RBAC). Siguiente: carga de datos maestros (ETL).

---

## Sesión 6 — Arquitectura de datos maestros e importación inicial (ETL y calidad del dato)
*UD 2 — Diseño de solución, roles e infraestructura funcional (cierre de la UD 2).*

### 6.1 Datos maestros vs. transaccionales ⭐
| Datos maestros (*master data*) | Datos transaccionales (*dynamic data*) |
|---|---|
| Entidades **estáticas o de evolución lenta** que sostienen la operativa: clientes, proveedores, productos, plan contable, empleados | **Operaciones diarias**: presupuestos, pedidos de compra, facturas, <mark>**movimientos de almacén**</mark> *(P48)* |
| Se definen **una sola vez** e intervienen en múltiples procesos y módulos | Hacen **referencia constante** a los datos maestros |

### 6.2 Ciclo ETL de migración de datos ⭐
**ETL = Extracción, Transformación y Carga (*Extract, Transform, Load*).**
1. **Extracción (*Extract*):** exportar datos desde sistemas legados, hojas de cálculo sueltas o ERPs anteriores.
2. **Transformación (*Transform*):** limpieza, <mark>normalización de formatos (fechas, NIF, teléfonos), eliminación de duplicados</mark> *(P39)* y adaptación al modelo de datos del ERP.
3. **Carga (*Load*):** importación masiva estructurada en la BD destino garantizando la **integridad referencial**.

### 6.3 Calidad del dato ⭐
**GIGO — "*Garbage In, Garbage Out*":** si se cargan datos basura, los informes y cuadros de mando del ERP darán decisiones erróneas.

**Criterios de calidad del dato maestro:**
- **Completitud:** campos obligatorios rellenos (NIF, correo, dirección).
- **Unicidad:** sin clientes ni productos duplicados.
- **Consistencia:** formatos estandarizados de fecha, moneda y mayúsculas/minúsculas.

### 6.4 Modelos técnicos clave de Odoo ⭐
**Contactos → `res.partner`**: <mark>unifica **clientes, proveedores, transportistas y contactos** (individuos o compañías) en **un mismo modelo**</mark> *(P46)*.
Campos clave para importar: `name` (nombre/razón social), `is_company` (empresa o individual), `vat` (NIF/CIF), `email`, `phone`, `street`, `country_id`.

**Productos:**
- `product.template` → **plantilla** de producto.
- <mark>`product.product` → **variante** de producto</mark> *(P55)* (p. ej. una camiseta = plantilla; "camiseta talla M roja" = variante).
- Atributos obligatorios:
  - **Tipo:** almacenable (*storable*), consumible (*consumable*) o servicio (*service*).
  - **Precio de venta** (`list_price`) y **coste** (`standard_price`).
  - **Categoría** (`categ_id`) y **unidad de medida** (`uom_id`).

**Infraestructura financiera:**
- **Plan General Contable** → `account.account` (cuentas de ingresos, gastos, clientes y proveedores).
- **Diarios contables** → `account.journal`, y **posiciones fiscales**.
- **Tarifas / listas de precios** → `product.pricelist` (reglas de descuento por cliente).

**⭐ Precedencia (orden) de carga** (de la base a la punta de la pirámide):
1. Tablas de soporte / financieras (países, impuestos, categorías…).
2. Productos (`product.template`).
3. Contactos (`res.partner`).
> <mark>Las tablas de soporte deben existir **antes** de importar productos o contactos</mark> *(P15)* (si no, las FK apuntarían a nada).

### 6.5 Formatos de archivo
| CSV (*Comma-Separated Values*) | XLSX (Excel) |
|---|---|
| Formato ligero estándar | Mantiene tipos de datos nativos |
| Requiere codificación **UTF-8** para acentos y "ñ" | Puede introducir errores de formato en fechas o códigos numéricos |

**Fila de cabecera (*header row*):** la primera línea debe contener los nombres de los campos exactos o reconocibles por el asistente de Odoo (p. ej. `name`, `email`, `phone`).

### 6.6 Identificador Externo (*External ID* / `id` / `xml_id`) ⭐
- **Clave alfanumérica única** que vincula un registro del archivo origen con la BD del ERP (ej. `import_partner_001`).
- **Utilidad:**
  - <mark>**Reimportar y actualizar datos sin duplicar** registros</mark> *(P25)*.
  - **Relacionar tablas entre archivos distintos** (p. ej. usar `import_partner_001` como cliente en un archivo de pedidos).
- En modo desarrollador: **Ajustes → Técnico → Estructura de datos → Identificadores externos** (modelo `ir.model.data`), que asocia **módulo + `xml_id` + `res_id`** (el ID entero nativo de PostgreSQL).

> Diferencia clave: `res_id` es el **ID interno** (número autoincremental de PostgreSQL); el **External ID** es un nombre legible y estable que tú controlas y que sobrevive entre importaciones.

### 6.7 Taller: importación paso a paso ⭐
1. **Descargar plantilla oficial:** módulo objetivo (Contactos o Inventario → Productos) → vista de lista → ⚙️ → *Importar registros* → *Descargar plantilla para importar*. Resultado: archivo con la estructura exacta que espera el sistema.
2. **Mapeo de columnas (*field mapping*):** cargar el .csv/.xlsx; Odoo **detecta las cabeceras automáticamente** comparándolas con los campos del modelo; <mark>si una no coincide se **mapea manualmente** (ej. "Teléfono móvil" → `mobile`)</mark> *(P45)*.
3. **Simulación (botón *Probar / Test*)** — obligatorio antes de importar: ejecuta las validaciones relacionales y de tipo **en memoria, sin escribir en PostgreSQL**. Resultado esperado: barra verde "*Everything seems valid*".
4. **Resolución de conflictos:** error típico = **falta de coincidencia relacional** (el nombre de una categoría o país no coincide exactamente). Opciones:
   - **Prevenir la importación:** parar y corregir el archivo fuente.
   - **Crear nuevos valores (*create new values*):** Odoo crea automáticamente la entidad relacionada que falta.
5. **Ejecución:** botón *Importar* tras el test en verde → `INSERT` masivos en PostgreSQL y **generación automática de los External IDs**.

**Verificación post-carga:** revisar fichas (direcciones, NIF, correos), comprobar vínculos (la categoría muestra sus productos) y comprobar los **contadores de registros** en la cabecera del listado.

### 6.8 Estrategia ante una importación fallida masiva ⭐
| *Soft deletion* | *Hard rollback* |
|---|---|
| Eliminación masiva desde la interfaz: seleccionar todos los registros erróneos → Acción → Eliminar | Reversión completa del entorno: restaurar el **backup .zip** hecho al inicio de la sesión en el *sandbox* |
| **Solo si no tienen transacciones vinculadas** | Cuando la carga ha corrompido datos clave |

### 6.9 Caso práctico de la PYME simulada
- `Clientes_Iniciales.csv`: 25 clientes corporativos con NIF y direcciones de España.
- `Catálogo_Productos.xlsx`: 15 productos almacenables + 5 servicios con precios y costes.
- Hito: la PYME queda parametrizada y con datos reales para operar.

**Siguiente (sesión 7, inicio de la UD 3):** Ciclo comercial I — CRM y gestión de ventas (*Order-to-Cash*).

---

## Sesión 7 — Ciclo comercial I: CRM y gestión estratégica de ventas (*Order-to-Cash*)
*UD 3 — Mapeo y explotación de procesos de negocio.*

### 7.1 El ciclo *Order-to-Cash* (O2C) ⭐
**Definición:** flujo operativo **transversal** que va **desde la captación del cliente hasta el cobro efectivo** de la venta <mark>(culmina con el cobro y su registro financiero)</mark> *(P49)*.

**Fases integradas en Odoo:**
1. **Captación y cualificación** → módulo **CRM** (iniciativas y oportunidades).
2. **Presupuestación y negociación** → módulo **Ventas** (tarifas y términos).
3. **Formalización** → confirmación del **pedido de venta** (*sales order*).
4. **Ejecución logística** → módulo **Inventario** (albarán de salida).
5. **Facturación y cobro** → módulo **Contabilidad** (factura y conciliación).

**Beneficio clave:** elimina las islas de información y da trazabilidad en tiempo real.

### 7.2 CRM vs. Ventas ⭐
| Módulo CRM (*Customer Relationship Management*) | Módulo Ventas (*Sales*) |
|---|---|
| Enfoque **Front Office**: interacción con prospectos **antes** de la venta | Enfoque **Back Office**: ejecución documental operativa |
| Objetivo: gestionar la relación comercial, medir probabilidades y optimizar la **tasa de conversión** | Objetivo: garantizar la precisión de precios, stock, compromisos de entrega y condiciones legales |

**Integración nativa:** <mark>el CRM actúa como **embudo de entrada** que alimenta directamente el circuito de Ventas</mark> *(P23)* (y de ahí Inventario y Facturación, ver fases del O2C).

### 7.3 De la iniciativa a la oportunidad ⭐
- **Iniciativa (*lead*):** contacto "frío" o no cualificado (formulario web, email, tarjeta de visita). Modelo: `crm.lead` con `type='lead'`.
- **Cualificación (*lead qualification*):** evaluación del potencial con criterios **BANT**:
  - **B**udget (presupuesto), <mark>**A**uthority (capacidad de decisión)</mark> *(P13)*, **N**eed (necesidad), **T**imeline (plazo).
- **Oportunidad (*opportunity*):** prospecto cualificado con interés real, presupuesto estimado y probabilidad de compra. En Odoo, el mismo `crm.lead` pasa a `type='opportunity'` y se vincula/crea el contacto en `res.partner`.

> Ojo: *lead* y *oportunidad* son **el mismo modelo** (`crm.lead`); lo que cambia es el campo `type`.

### 7.4 El *pipeline* comercial (vista Kanban)
- Representación visual de las oportunidades organizadas por **etapas (*stages*)**: Nuevo → Calificado → Propuesta → Ganado/Perdido. Se avanza **arrastrando y soltando** (*drag & drop*).
- **Tarjeta de oportunidad:** título, cliente (`res.partner`), valor estimado, **estrellas de prioridad (1 a 3)** y comercial asignado.
- ⭐ <mark>**Ingreso esperado (*expected revenue*) = valor estimado × probabilidad de éxito (%)**</mark> *(P31)*.
  Ej.: oportunidad de 10.000 € al 30 % → ingreso esperado 3.000 €.

### 7.5 Chatter y actividades
- **Chatter:** registro histórico **inmutable** de interacciones, notas internas y correos.
- <mark>**Actividades programadas (*scheduled activities*)**</mark> *(P7)*: tipos llamada, reunión, correo, documento, firma; <mark>con fecha límite (*due date*) y responsable</mark> *(P7)*.
- **Semáforo:** 🟢 verde = actividad futura programada · 🟠 naranja = pendiente para hoy · 🔴 rojo = vencida (alerta).

### 7.6 Análisis del *pipeline* y KPIs
Vistas de informe: gráficos de barras, **tablas dinámicas (*pivot*)** y vista de lista.
**KPIs:**
- **Tasa de conversión (*win/loss ratio*):** % de oportunidades cerradas con éxito.
- **Tiempo medio de cierre:** días promedio hasta la firma.
- <mark>**Motivos de pérdida (*lost reasons*):** patrones de fallo ("precio elevado"</mark> *(P10)*, "sin stock", "competencia").

### 7.7 Transición CRM → Ventas
- Botón inteligente **"Nueva cotización / presupuesto"** desde la ficha de la oportunidad.
- **Herencia de datos:** <mark>Odoo arrastra automáticamente el cliente (`res.partner`), comercial, origen y notas de negociación</mark> *(P12)*.
- ⭐ **Estados del documento comercial:** **Borrador (*quotation*) → Cotización enviada (*quotation sent*) → Pedido de venta (*sales order*)**.

### 7.8 Anatomía de un presupuesto
- **Encabezado:** cliente, dirección de facturación y de entrega, tarifa/lista de precios, validez y términos de pago.
- **Líneas de pedido (`order_line`):** producto, descripción, cantidad, precio unitario, impuestos e importe.
- **Cálculo automático:** subtotal + impuestos (IVA / IGIC) = total.

### 7.9 Tarifas (`product.pricelist`) ⭐
Motor de precios dinámico según segmento de cliente, divisa o volumen. Tipos de reglas:
1. **Precios fijos por cliente/grupo** (p. ej. tarifa mayorista vs. minorista).
2. **Descuentos por volumen** (descuento al superar X unidades).
3. **Fórmulas dinámicas:** calculadas sobre el precio de lista o sobre el coste con margen.

**Descuentos directos:** se activa la columna "Descuento %" en la configuración de Ventas.

### 7.10 Presupuestos digitales
- **Envío por correo:** PDF adjunto generado automáticamente + enlace al **Portal de Cliente**.
- **Portal web:** el cliente revisa la propuesta, consulta condiciones y chatea en vivo.
- **Firma y pago online (*online signature & payment*):** el cliente acepta y firma desde el navegador y el presupuesto pasa **automáticamente** a pedido confirmado.
- **Plantillas de presupuesto (*quotation templates*):** estandarizan ofertas recurrentes (productos, secciones y notas predeterminadas).
- **Productos opcionales (*cross-selling* / *up-selling*):** ofertas sugeridas en el portal (garantía extendida, kit de mantenimiento).
- Beneficio: ofertas más rápidas y mayor valor medio del pedido.

> *Cross-selling* = vender algo complementario (ratón con el portátil); *up-selling* = vender una versión superior (el portátil con más RAM).

### 7.11 El hito de la confirmación ⭐
Al pulsar **"Confirmar"** (manual, o automático tras firma/pago online):
1. Se **bloquean** las condiciones comerciales contractuales.
2. El documento pasa a **pedido de venta (`sale.order`)**.
3. La oportunidad del CRM pasa automáticamente a **Ganada (*won*)**.
4. Se disparan los flujos de ejecución (logística, proyectos, facturación).

**Impacto en inventario (`stock.picking`):** para productos **almacenables**, la confirmación genera automáticamente un **albarán de salida (*delivery order*)**.

| Stock físico (*on hand*) | Stock pronosticado (*forecasted*) |
|---|---|
| Existencias reales en las estanterías | <mark>**Físico + recepciones pendientes − reservas de venta**</mark> *(P22)* |

**Reserva automática:** Odoo bloquea unidades para evitar vender dos veces el mismo inventario.

### 7.12 *Smart buttons* y documento único integrado
Desde la ficha de oportunidad o pedido, acceso directo a: **Entregas** (estado del envío), **Facturas** (estado de facturación y cobro) y **Tareas/Proyectos** (si se vendieron servicios).
> **Documento único integrado:** toda la transacción comparte un hilo conductor indeleble en la BD relacional.

### 7.13 Ejercicio guiado (resumen)
1. CRM → nueva oportunidad "Suministro Mobiliario Oficina – Empresa Azure Interior", ingreso estimado 6.600 €, 3 estrellas.
2. Arrastrar por las etapas Nuevo → Calificado → Propuesta; programar "Llamada de seguimiento" en el *chatter*.
3. "Nueva cotización" → tarifa "Mayorista (5 % desc.)" → 3 × Escritorio Grande → 5 % de descuento adicional en la línea → "Ver vista previa del cliente".
4. Confirmar → comprobar `sale.order`, oportunidad **Ganada**, *smart button* "Entrega" y **reserva de 3 unidades** en el almacén.

---

## Sesión 8 — Ciclo comercial II: facturación, cobros y conciliación financiera
*Cierre del ciclo Order-to-Cash.*

### 8.1 El tramo financiero del O2C
Presupuesto enviado → Pedido confirmado → Albarán entregado → **Factura de cliente** → **Cobro e ingreso bancario**.
- **Riesgo del desfase operativo:** **vender no es cobrar**; sin control de vencimientos y cobros se paraliza la tesorería de la PYME.
- **Beneficio de la integración:** borradores contables generados sin reintroducir datos → consistencia total entre ventas, almacén y finanzas.

### 8.2 Políticas de facturación (en el producto, `product.template`) ⭐
| Facturar lo **pedido** (*ordered quantities*) | Facturar lo **entregado** (*delivered quantities*) |
|---|---|
| La factura se genera directamente tras confirmar el pedido | Requiere validar antes el **albarán de salida** (`stock.picking`) |
| Habitual en **servicios** o pagos por adelantado | Estándar en **distribución y productos almacenables** |

**Protección contra sobrefacturación:** Odoo impide facturar unidades que no han salido físicamente del almacén si la política lo exige.

### 8.3 Asistente "Crear factura" (*Create Invoice*)
1. **Factura regular:** por el total disponible según la política de facturación.
2. <mark>**Anticipo / depósito**</mark> *(P40)* (porcentaje o importe fijo): <mark>factura previa que se **descuenta automáticamente** de la factura final</mark> *(P40)*.

⭐ La factura se crea **siempre en estado Borrador (*draft*)** para poder revisarla antes de publicarla.

### 8.4 Modelo técnico unificado ⭐
- **`account.move`** (tabla principal): gestiona **facturas de cliente, facturas de proveedor y asientos manuales**. Campos clave: `partner_id` (cliente), `invoice_date` (emisión), `invoice_date_due` (vencimiento), `journal_id` (diario), `payment_reference` (referencia de cobro), `state`, `amount_total`, `amount_untaxed`.
- **`account.move.line`** (detalle): líneas del documento e imputaciones de **débito/crédito** (`account_id`, `product_id`, `quantity`, `price_unit`, `debit`, `credit`, `balance`…).

> Relación: un `account.move` tiene muchas `account.move.line` (One2many) → cabecera / líneas, como pedido / líneas de pedido.

### 8.5 Términos de pago (`account.payment.term`)
Reglas para calcular las fechas de vencimiento. Ejemplos: pago al contado; 30 días fin de mes; **pagos fraccionados** (50 % al contado y 50 % a 60 días). Odoo genera automáticamente varias líneas de vencimiento en la cuenta del cliente.

### 8.6 Confirmar la factura: *Draft → Posted* ⭐
Genera una imputación **inmutable** en el **libro diario de ventas**. Asiento contable automático:
| Debe | Haber |
|---|---|
| <mark>**Clientes** (ej. cuenta 430000) por el **total** de la factura</mark> *(P21)* | **Ventas/ingresos** (ej. cuenta 700000) por la **base imponible** |
| | **IVA repercutido** (ej. cuenta 477000) por la **cuota** del impuesto |

Ej.: venta de 1.000 € + 21 % IVA → Debe 430: 1.210 € / Haber 700: 1.000 € y 477: 210 €.

**Secuencia automática:** número oficial y correlativo de factura (ej. `INV/2026/00012`).

> En las diapositivas las cuentas aparecen como 43000000, 7000000 y 4770000 (formato de cuenta con más dígitos); lo importante es el grupo del PGC: **430** clientes, **700** ventas, **477** IVA repercutido.

### 8.7 Canales de comunicación de la factura
- **Correo:** PDF oficial adjunto generado al momento.
- **Portal web del cliente:** consulta facturas pendientes, descarga PDFs y paga en línea.
- **Facturación electrónica:** formatos estándar (**FacturaE, UBL/XML**) e integración con pasarelas de cobro.

### 8.8 Registro de cobros ⭐
Botón **"Registrar pago" (*Register Payment*)** en la factura. Parámetros:
- **Diario de cobro:** Banco o Caja (efectivo).
- **Método de pago:** transferencia, tarjeta, cheque, TPV.
- **Importe:** admite cobros **totales o parciales**.

Estado de la factura → **En proceso de pago (*in payment*)** o **Pagado (*paid*)**.

### 8.9 Diarios financieros en Odoo
Ventas · Compras · Banco · Caja · Operaciones varias.
**Importación de extractos bancarios:** ficheros **Norma 43**, **OFX**, **CSV** o sincronización directa con pasarelas bancarias. Objetivo: tener en el ERP el reflejo exacto de los movimientos reales del banco.

### 8.10 Conciliación bancaria ⭐
**Definición:** proceso de **casar cada apunte del extracto bancario** con su **asiento de cobro/pago o factura** en el ERP.
- **Motor de coincidencia (reglas de conciliación):** empareja automáticamente por **importe, referencia de pago, NIF o nombre del cliente**.
- **Cierre del ciclo:** la conciliación cambia definitivamente el estado de "**En proceso de pago**" a **Conciliado / Pagado**.

> Flujo completo de estados: **Borrador → Publicada (*posted*) → En proceso de pago → Pagada (conciliada)**.

### 8.11 Control de deuda
- **Análisis de vencimientos (*aged receivables*):** facturas vencidas por tramos (0–30, 30–60, +90 días).
- **Niveles de reclamación (*follow-up levels*):** avisos escalonados automáticos, desde correos de cortesía hasta cartas formales con recargos de demora.
- **Límite de crédito por cliente (*credit limit*):** bloquea nuevos presupuestos a clientes con deudas vencidas sin pagar.

### 8.12 Excepciones: factura rectificativa / abono ⭐
- **No se puede eliminar ni modificar** jurídicamente una factura **ya publicada (*posted*)**.
- <mark>**Factura rectificativa / abono (*credit note*)**</mark> *(P2)*: documento contable **inverso** que anula total o parcialmente el saldo de la original.
- Casos: <mark>devolución de mercancía dañada</mark> *(P2)*, errores de precio, descuentos posteriores.

### 8.13 Explotación analítica
- **Cuenta de Pérdidas y Ganancias (P&L):** balance acumulado de ingresos y gastos.
- **Flujo de caja (*cash flow statement*):** entradas y salidas efectivas de liquidez en el tiempo.
- **Cuadros de mando y tablas dinámicas:** filtrado por periodos, canales o segmentos.

### 8.14 Hilo conductor: *smart buttons* desde el pedido (`sale.order`)
→ **Entregas** (`stock.picking`) · **Facturas** (`account.move`) · **Pagos** (`account.payment`).

### 8.15 Ejercicio guiado (resumen)
1. Pedido de Azure Interior → *Crear factura* (regular) → revisar el borrador (`account.move`, cuenta de ingresos, IVA) → Confirmar → secuencia `INV/2026/00001`.
2. *Registrar pago* → diario Banco → cobro parcial del 50 % → estado "En proceso de pago" con pendiente actualizado → segundo pago del 50 %.
3. Contabilidad → Cuadro de mando → Banco → crear línea de extracto (transferencia) → Conciliación → validar → factura **Pagada**.

---

## Sesión 9 — Cadena de suministro I: gestión estratégica del aprovisionamiento (*Procure-to-Pay*)
*UD 3. (La portada de esta presentación pone "Sesión 8", pero es el archivo y el contenido de la sesión 9.)*

### 9.1 El ciclo *Procure-to-Pay* (P2P) ⭐
**Definición:** flujo operativo y financiero transversal **desde la detección de una necesidad de material hasta el pago definitivo al proveedor**. Es el "espejo" del O2C, pero desde el lado de las compras.

**Fases integradas en el ERP:**
1. **Detección y selección:** solicitud de presupuesto (**RFQ**, *Request for Quotation*).
2. **Negociación:** comparación de ofertas alternativas (*purchase alternatives*).
3. **Formalización contractual:** confirmación del **pedido de compra** (**PO**, *Purchase Order*).
4. **Recepción física:** entrada en almacén y albarán de recepción (`stock.picking` de entrada / IN).
5. **Verificación contable:** registro y validación de la **factura de proveedor** (`account.move` de entrada).

### 9.2 Modelos y parametrización
- **Proveedor (`res.partner`):** clasificado como proveedor, NIF, dirección fiscal, cuenta bancaria y plazos de pago por defecto.
- **Producto (`product.template`), pestaña Compras:**
  - Proveedor principal y secundarios.
  - **Precio de coste base** (`standard_price`): importe estimado de adquisición.
  - <mark>**Política de facturación de compras:** cantidades **pedidas** (*ordered*) vs. cantidades **recibidas** (*received*)</mark> *(P35)*.

### 9.3 Escalados de precios del proveedor
- Reglas de precio según cantidad mínima (ej. **1 unidad a 1.400 €** vs. **10 unidades a 1.000 €/u**).
- Al indicar la cantidad en la RFQ, **Odoo elige automáticamente el precio unitario** de esa escala.
- Protege el margen: compras al coste óptimo y sin errores manuales de precio.

### 9.4 La RFQ: `purchase.order` en borrador ⭐
- Objeto técnico que guarda la propuesta de compra al proveedor.
- **Encabezado:** proveedor (`partner_id`), fecha límite (`date_order`), términos de pago, referencia del proveedor.
- **Líneas (`purchase.order.line`):** producto (`product_id`), cantidad, precio unitario esperado, impuestos, subtotal.
- **Comunicación:** botón "Enviar por correo" (*Send by Email*) con PDF oficial adjunto; portal web de proveedores; trazabilidad en el *chatter* (correos enviados, respuestas, cambios).

> Fíjate en el paralelismo: en ventas, `sale.order` + `sale.order.line`; en compras, `purchase.order` + `purchase.order.line`. **RFQ y PO son el mismo modelo** (`purchase.order`) en distintos estados, igual que presupuesto y pedido de venta son `sale.order`.

### 9.5 Ofertas alternativas y acuerdos de compra
- Se activan en Ajustes de Compras: **Purchase Agreements / Alternatives**.
- **Flujo:** RFQ a un proveedor de referencia → <mark>**"Crear alternativa"** (duplica la RFQ vinculándola a otros proveedores)</mark> *(P30)* → introducir las cotizaciones recibidas.
- <mark>**Vista comparativa de líneas (*compare product lines*):** elegir la mejor oferta por **precio y plazo de entrega**</mark> *(P30)*.
- **Pedidos abiertos (*blanket orders*):** acuerdos a largo plazo para comprar volúmenes prefijados en varias entregas periódicas.
- **Licitaciones (*call for tenders*):** convocatorias competitivas abiertas a varios proveedores.
- Sirven para asegurar suministros recurrentes negociando precios globales al inicio del año fiscal.

### 9.6 Confirmación: RFQ → PO ⭐
Botón **"Confirmar orden"** (*Confirm Order*):
1. Estado de **RFQ enviada** → **Orden de compra** (*purchase order*).
2. **Bloqueo** de precios y cantidades acordados.
3. Las RFQ alternativas no seleccionadas se **cancelan o se mantienen** (*Cancel / Keep Alternatives*).

### 9.7 Integración Compras → Inventario ⭐
- <mark>Para productos **almacenables**, confirmar el PO genera **al instante** una **recepción** (`stock.picking` de tipo **Incoming**)</mark> *(P4)*.
- **Recepción en muelle:**
  - Identificador oficial del documento de entrada (ej. `WH/IN/00001`).
  - Control de cantidad pedida vs. recibida (*Done / Realizado*).
  - Si la entrega es incompleta → **pedido pendiente (*backorder*)** automático por lo que falta: <mark>un albarán por las unidades pendientes, **vinculado al pedido original**</mark> *(P42)*.
- **Smart buttons** desde `purchase.order`: **Recepción** (icono del camión) y **Facturas de proveedor** (*vendor bills*).

### 9.8 Factura de proveedor y *3-Way Matching* ⭐⭐
- Documento contable: **`account.move` de tipo `in_invoice`**, creada desde el PO o desde Contabilidad.
- **Emparejamiento triple (*3-way matching*):** *(P32: la respuesta son los tres documentos en amarillo)* verificación cruzada automática entre:
  1. <mark>**Pedido de compra (PO)**</mark> *(P32)*: precios y cantidades contratados.
  2. <mark>**Albarán de entrada (*receipt*)**</mark> *(P32)*: unidades recibidas físicamente.
  3. <mark>**Factura del proveedor (*vendor bill*)**</mark> *(P32)*: importes y conceptos facturados.
- Solo se paga si **los tres coinciden**.

> Tipos de `account.move` para no liarse: `out_invoice` = factura de **cliente** (ventas, sesión 8); `in_invoice` = factura de **proveedor** (compras).

### 9.9 Discrepancias y su resolución
- **Detección:** diferencia entre la factura del proveedor y el borrador que autocompleta Odoo (ej. cobra 1.100 € cuando se acordaron 1.000 €).
- **Resolución:** avisar al proveedor por el *chatter* pidiendo corrección → emisión de una **nota de crédito / factura rectificativa** (*credit note*) vinculada que ajusta el saldo del proveedor.
  (Discrepancia identificada → análisis → comunicación → reconocimiento del proveedor → nota de crédito → saldo ajustado.)

### 9.10 Digitalización y contabilidad de gastos
- **OCR / IA:** subes el PDF o la imagen de la factura y Odoo extrae proveedor, fechas e importes.
- **Cuentas de gasto:** mapeo automático (ej. **600000 Compras**, **621000 Arrendamientos**).
- **Gastos diferidos:** reparto de un gasto en varios periodos (ej. póliza de seguro anual).

### 9.11 Analítica de compras (Informes → Compras) — KPIs de SCM
- Volumen total de compras por proveedor y categoría.
- <mark>Desviación media de plazos de entrega (**lead time**)</mark> *(P41)*.
- Evolución histórica de los precios de coste.
> **SCM** = *Supply Chain Management* (gestión de la cadena de suministro).

### 9.12 Talleres (resumen)
1. **Producto y proveedor:** Compras → Productos → "Escritorio Grande", almacenable, PVP 2.200 € → pestaña Compras: proveedor "Muebles Madero", escala 1 u = 1.400 € y 10 u = 1.000 €/u.
2. **RFQ → PO:** Compras → Solicitudes de cotización → Nuevo → Muebles Madero, 10 escritorios (el precio pasa solo a 1.000 €) → "Crear alternativa" con otro proveedor → "Confirmar orden".
3. **Recepción y factura:** *smart button* Recepción → Validar (entran 10 escritorios) → "Crear factura" → editar a 1.100 €/u para provocar la discrepancia → mensaje en el *chatter* pidiendo nota de crédito → publicar.

**Siguiente (sesión 10, Cadena de suministro II):** logística, almacén y reglas de reabastecimiento; valoración de inventario (**FIFO / precio medio**), ubicaciones avanzadas y compras automáticas por **stock mínimo**.

---

## Sesión 10 — Inventario y almacén 🆕 (sin diapositivas en esta carpeta)
*Este bloque no estaba en las sesiones 1–9, pero 5 preguntas de ejemplo caen aquí. Las respuestas correctas salen del PDF de preguntas; las explicaciones son el funcionamiento estándar de Odoo, así que contrástalas con las diapositivas de la sesión 10 si las consigues.*

### 10.1 Tipos de transferencia (`stock.picking`)
| Tipo | Cuándo |
|---|---|
| Recepción (IN) | Entra mercancía del proveedor |
| Entrega (OUT) | Sale mercancía hacia el cliente |
| <mark>**Transferencia interna (INT)**</mark> *(P14)* | <mark>**Mover mercancía entre ubicaciones del propio almacén** (de estantería a estantería)</mark> *(P14)* |
| Desguace / merma (*scrap*) | Dar de baja producto roto o perdido |

### 10.2 Reglas de entrada (*putaway*) 🎯 **[P27]**
Dirigen lo que **acaba de llegar** a una ubicación concreta según el **producto o su categoría** (p. ej. categoría X → zona A). No confundir con FEFO, que es una estrategia de **salida**.

### 10.3 Estrategias de salida y valoración
- **FIFO** (*First In, First Out*): sale primero lo que entró primero.
- **LIFO** (*Last In, First Out*): sale primero lo último que entró.
- <mark>**FEFO** (*First Expired, First Out*): **sale primero el lote con la caducidad más cercana**</mark> *(P43)*.
- **AVCO** (*Average Cost*): valoración a **coste medio** (método de valoración, no de salida).

### 10.4 Reabastecimiento
- **Regla de stock mínimo** (*reordering rule*: mínimo / máximo / múltiplo): salta cuando el **stock pronosticado baja del mínimo** y <mark>propone pedir **hasta llegar al máximo**, redondeando al múltiplo</mark> *(P51)*.
  Ej.: mín 5, máx 20, múltiplo 1, pronosticado 2 → 20 − 2 = **18 unidades**.
- **MTO (*Make To Order*, bajo pedido)**: <mark>lo **dispara un pedido de cliente confirmado**</mark> *(P19)*, no el nivel de stock.

---

## 🔁 Repaso final: comparativas y glosario

### O2C vs. P2P ⭐
| | *Order-to-Cash* (ventas) | *Procure-to-Pay* (compras) |
|---|---|---|
| Empieza en | Captación del cliente (CRM: lead → oportunidad) | Necesidad de material (RFQ) |
| Documento de oferta | Presupuesto (`sale.order` en borrador) | RFQ (`purchase.order` en borrador) |
| Al confirmar | Pedido de venta (`sale.order`) | Orden de compra (`purchase.order`) |
| Movimiento de almacén | Albarán de **salida** (*delivery order*, `stock.picking` OUT) | **Recepción** (*receipt*, `stock.picking` IN) |
| Factura | De cliente (`account.move` `out_invoice`) | De proveedor (`account.move` `in_invoice`) |
| Dinero | **Cobro** + conciliación bancaria | **Pago** al proveedor |
| Política de facturación | Pedido vs. **entregado** | Pedido vs. **recibido** |
| Control clave | Límite de crédito, reclamación de deuda | *3-way matching* |

### Modelos técnicos de Odoo (chuleta)
| Modelo | Qué es |
|---|---|
| `res.partner` | Contactos: clientes, proveedores, transportistas… (todos en uno) |
| `product.template` / `product.product` | Plantilla de producto / variante |
| `product.pricelist` | Tarifas / listas de precios |
| `crm.lead` | Iniciativas (`type='lead'`) y oportunidades (`type='opportunity'`) |
| `sale.order` / `sale.order.line` | Presupuesto–pedido de venta / sus líneas |
| `purchase.order` / `purchase.order.line` | RFQ–orden de compra / sus líneas |
| `stock.picking` | Albaranes: entradas (IN) y salidas (OUT) de almacén |
| `account.move` / `account.move.line` | Facturas y asientos / sus líneas (debe/haber) |
| `account.payment` | Pagos y cobros |
| `account.payment.term` | Términos de pago (vencimientos) |
| `account.account` | Cuentas del plan contable |
| `account.journal` | Diarios contables (ventas, compras, banco, caja…) |
| `ir.model.access` | Permisos CRUD por modelo (ACL) |
| `ir.rule` | Reglas de registro (filtran filas con dominios) |
| `ir.model.data` | Identificadores externos (módulo + `xml_id` + `res_id`) |

### Siglas
| Sigla | Significado |
|---|---|
| ERP | *Enterprise Resource Planning* |
| CRM | *Customer Relationship Management* |
| SGE | Sistemas de Gestión Empresarial |
| SSOT | *Single Source of Truth* (dato único) |
| ICS / MRP / MRP II | *Inventory Control Systems* / *Material Requirements Planning* / *Manufacturing Resources Planning* |
| PMP / BOM | Programa Maestro de Producción / *Bill of Materials* (lista de materiales) |
| TPV | Terminal Punto de Venta (*Point of Sale*) |
| TCO | *Total Cost of Ownership* (coste total de propiedad) |
| ROI | *Return on Investment* |
| CapEx / OpEx | Gasto de capital / gasto operativo |
| SaaS / PaaS / IaaS | *Software / Platform / Infrastructure as a Service* |
| SPA | *Single Page Application* |
| OWL | *Odoo Web Library* |
| ORM | *Object-Relational Mapping* |
| JSON-RPC | Protocolo de llamadas remotas con JSON (cliente ↔ servidor Odoo) |
| ACL | *Access Control List* |
| RBAC | *Role-Based Access Control* |
| SoD | *Segregation of Duties* (segregación de funciones) |
| RGPD | Reglamento General de Protección de Datos |
| ETL | *Extract, Transform, Load* |
| GIGO | *Garbage In, Garbage Out* |
| BANT | *Budget, Authority, Need, Timeline* |
| KPI | *Key Performance Indicator* |
| O2C / P2P | *Order-to-Cash* / *Procure-to-Pay* |
| RFQ / PO | *Request for Quotation* / *Purchase Order* |
| PGC | Plan General Contable |
| P&L | *Profit and Loss* (pérdidas y ganancias) |
| SCM | *Supply Chain Management* |
| FIFO | *First In, First Out* |

### Preguntas de autoevaluación
1. ¿Qué son las "islas de información" y qué cuatro costes operativos provocan?
2. Define ERP y explica el principio SSOT con un ejemplo.
3. Ordena y explica ICS, MRP y MRP II.
4. Diferencia tablas maestras y transaccionales con dos ejemplos de cada una.
5. Diferencia ERP horizontal y vertical. ¿Y los tres *tiers* del mercado?
6. ¿Qué es el *vendor lock-in*? ¿Qué es la soberanía tecnológica?
7. Explica el modelo *open-core* de Odoo (Community vs. Enterprise, licencia LGPLv3).
8. Compara On-Premise y Cloud en términos de CapEx/OpEx, ventajas e inconvenientes.
9. Compara Odoo Online, Odoo.sh y Self-hosted (mantenimiento, código propio, perfil).
10. ¿Qué es el TCO y por qué se habla de la "regla del iceberg"?
11. Describe las tres capas de Odoo y la tecnología de cada una.
12. ¿Qué hace el ORM? Explica Many2one, One2many y Many2many.
13. Describe el "viaje del dato" al confirmar un pedido (5 pasos).
14. ¿Para qué sirve un entorno *sandbox*? ¿Cuándo hay que hacer *backup*? ¿Qué contiene el .zip?
15. Explica RBAC, mínimos privilegios y SoD con un ejemplo de conflicto.
16. Diferencia `ir.model.access` e `ir.rule`.
17. Explica las fases ETL y los criterios de calidad del dato. ¿Qué es GIGO?
18. ¿Qué es un External ID y para qué sirve? ¿En qué orden se cargan los datos maestros?
19. Diferencia *soft deletion* y *hard rollback*.
20. Explica las fases del O2C. ¿Qué diferencia hay entre *lead* y oportunidad? ¿Qué es BANT?
21. ¿Cómo se calcula el ingreso esperado? ¿Y el stock pronosticado?
22. ¿Qué ocurre en el sistema al confirmar un presupuesto?
23. Diferencia facturar lo pedido y facturar lo entregado.
24. Escribe el asiento contable de una factura de venta de 1.000 € + 21 % IVA.
25. ¿Qué es la conciliación bancaria? ¿Por qué no se puede borrar una factura publicada y qué se hace en su lugar?
26. Explica las fases del P2P y el *3-way matching*. ¿Qué es un *backorder*?

---

### ⚠️ Notas sobre las diapositivas
- La numeración de "próxima sesión" en algunas diapositivas no cuadra con los archivos (la sesión 4 enlaza con la 7, la 5 con una "sesión 9 de ETL" que en realidad es la 6, y la portada de la 9 dice "Sesión 8"). Los apuntes siguen el **orden de los archivos** (Sesión 01…09).
- En la sesión 1, la diapositiva "La información como activo estratégico" repite "Centralizada y accesible" dos veces (probable errata del original).
