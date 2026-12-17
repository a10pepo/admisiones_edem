# Estrategia de Research · Admisiones de Másteres EDEM

**Issue #13 · Equipo MUX ·**

### Contexto y Enfoque

Este plan parte de la entrevista inicial con Admisiones (SES01), realizada con P01 y P02 (gestores de admisiones de máster) y P03 (responsable del área). Cada dato incluye su evidencia (participante y minuto) y lo que falta por confirmar aparece marcado como [PENDIENTE]. El objetivo ahora es contrastarla directamente con los aspirantes, cruzarla con datos reales y validar qué es técnicamente viable.

La estrategia avanza en cinco pasos:

1. **Encuadre con Admisiones (hecho):** Permitió desplazar el foco de la caída final a los problemas en la entrada (SQL) y la carga operativa interna.
2. **Escuchar al candidato:** Entrevistar a aspirantes empezando por quienes se inscribieron pero no agendaron cita (SEG3a), punto donde Admisiones pierde visibilidad (P03, 32:12).
3. **Medir con datos:** Analizar volumen y conversión por etapa (SharePoint, HubSpot y reportes de KPIs) para saber dónde y cuánto se pierde.
4. **Comprobar viabilidad:** Reunirse con Tecnología y Data, ya que el éxito para Admisiones exige que la mejora sea implementable (P03, 02:55).
5. **Triangular y decidir:** Cruzar entrevistas, datos y viabilidad para puntuar cada etapa y priorizar la solución.

**Principios de trabajo:** buscar episodios concretos en lugar de opiniones, empezar por el perfil más difícil (SEG3a), no mostrar las hipótesis a ningún participante y mantener cada conclusión trazable a su evidencia.

### 1. Objetivo, Éxito y Alcance

- **Objetivo:** Entender qué dificultades surgen desde que entra un candidato inscrito (SQL) hasta que paga la reserva, por qué ocurren y cómo afectan a Admisiones y al aspirante, para priorizar una mejora sencilla y eficiente.
- **Qué es éxito para EDEM:** Una solución implementable, aunque sea parcial—que ahorre carga de trabajo (P03, 02:32; P01, 02:42). P03 lo concreta en cuatro metas. Una herramienta estable, reportes sencillos, mayor claridad para el candidato en picos de demanda y facilidad para volcar datos tras las entrevistas.
- **Alcance:** Cubre los 8 másteres presenciales desde la inscripción (SQL) hasta el pago de la reserva o pago total en pronto pago / Early Bird (P03). Quedan fuera las mensualidades posteriores (coordinación), Grado, Executive, Online, la captación previa de Leads (Marketing) y las becas, ya inexistentes en máster.
- **Reparto del equipo:** P02 gestiona Marketing y Venta Digital, Diseño UX/UI y Desarrollo. P01 gestiona IA, Big Data & Cloud (cuyo grupo A suele llenarse en abril, P01), Fintech y BI, RRHH, Logística y el MBA (que exige filtro previo de CV y B2 de inglés o prueba de nivel antes de dar cita, P01).
  - **Conclusión** Ambos se cubren mutuamente (P01 y P02)

### 2. El Proceso Actual de Admisión

El recorrido completo desde la captación hasta la matrícula sigue nueve etapas:

| Etapa | Qué ocurre | Herramienta | Evidencia |
|---|---|---|---|
| **Lead** | Pide información. Lo gestiona Marketing, no Admisiones. | HubSpot | P03, 04:23 |
| **SQL (inscripción)** | Se inscribe y recibe un email para subir documentación y pedir cita. Si no avanza, Admisiones contacta por teléfono, email o WhatsApp. | HubSpot | P01, 05:13; P03, 09:57 |
| **Documentación** | Sube CV, notas, título, idiomas y expectativas. Si se acerca la cita sin documentos (o viceversa), salta un aviso automático. | Typefor… | P01, 05:13; P03, 18:54 |
| **Cita** | El candidato elige hueco. En el MBA, Admisiones habilita la cita tras revisar el CV. | Booking… | P01, 05:13; P03, 39:25 |
| **Entrevista** | Presencial u online con plantilla. Se resume con un prompt común de Copilot y se informa cuándo llegará la resolución. | SharePo… | P01, 49:28; P01, 21:37 |
| **Comité** | Reunión semanal interna (y a veces con coordinación) para revisar casos con dudas. | Interno | P01, 05:13; P02, 51:03 |
| **Resolución** | Admitido, standby (prueba de nivel o 2.ª entrevista) o rechazado. Se llama y se envía email con programa, contratación y 15 días para reservar. | Teléfono… | P01, 05:13; P01, 21:37 |
| **Contratación y pago** | Rellena datos de facturación ("oportunidad") y Administración factura. Al pagar pasa a "cliente". Impagos y pronto pago/Early Bird se siguen a mano. | SharePo… | P01, 17:39; P03, 24:51 |
| **Visado (si aplica)** | Certificado de admisión hecho a mano. El alumno tramita el visado con apoyo de un partner externo. | Manual | P01, 1:09:11 |

Tienen un buzón compartido en Outlook recibe avisos de cada paso. La convocatoria abre en noviembre o diciembre y cierra al llenar plazas o iniciar clases, con picos en abril-mayo y fin del Early Bird (P03)

**Operativa y calendario:** SharePoint usa los estados *SQL, admitido, solo admitido* (aceptado pero con dudas como el precio), *standby, rechazado, oportunidad* y *cliente*; las bajas se registran en HubSpot (P01).

### 3. Principales Dolores y Restricciones

Admisiones identifica once puntos de dolor principales:

| ID | Dolor | Ejemplo concreto | Etapa | Evidencia |
|---|---|---|---|---|
| **D1** | SQL que solo buscan información ("mayor frustración") | Tras 45 min de entrevista preguntan el precio, quitando hueco a otros candidatos. | SQL → entrevista | P03, 26:37 |
| **D2** | Reportar datos es lento y da errores | Listas separadas por máster sin vista global; conteo manual; HubSpot marca 46 y SharePoint 47. | Registro y reporte | P03, 29:37; P02, 1:21:41 |
| **D3** | SharePoint no aguanta la carga | Con mucho volumen va lento y el mismo filtro arroja cifras distintas. | Herramienta | P03, 1:20:51 |
| **D4** | Volcar notas tras la entrevista | Entre citas seguidas no da tiempo y luego dudan si lo registraron. | Entrevista → registro | P01, 1:20:11 |
| **D5** | Dudas acumuladas en picos | Consultas de facturas, IBAN o forma de pago tardan hasta el día siguiente o viernes. | Contratación → pago | P02, 41:46; P03, 45:31 |
| **D6** | Llamadas y seguimientos manuales | Llamar al entrar el SQL, para agendar cita, admitir y reclamar pagos. | Todo el proceso | P02, 43:24 |
| **D7** | Sin autonomía en emails y automatizaciones | Cada ajuste exige un ticket a Tecnología y esperar días para probarlo. | Preparación y envíos | P03, 47:08 |
| **D8** | Bajas sin motivo ("ghosting") | Principal fuga antes de la entrevista; luego desaparecen sin explicar por qué. | SQL → cita | P03, 1:03:20 |
| **D9** | Dudas repetidas tras la entrevista | Preguntan cómo funcionan las prácticas pese a haber recibido el dossier. | Post-entrevista | P01, 1:00:21 |
| **D10** | El candidato no ve su progreso | No existe un panel de estado; el proceso solo se explica en las FAQ web. | Antes de inscribirse | P02, 21:14 |
| **D11** | Visados (poco frecuente) | Certificados manuales y bajas de última hora con grupos ya cerrados. | Después del pago | P01, 1:09:11 |

**Restricciones de diseño:** permitir que el candidato pueda ver su avance de la fase de proceso de selección, sin quitar a Admisiones la capacidad de supervisar. Posibilidades técnicas: ajustarse al presupuesto; seguir utilizando las herramientas actuales (HubSpot, Business Central y Typeform); y tener en cuenta que los cambios en la web de captación dependen del equipo de Marketing (P03)

## Hipótesis y Criterios de Selección

| ID | Creemos que... | Estado | Cómo se valida |
|---|---|---|---|
| **H1** | Los pasos manuales generan esperas y errores | Apoy… | Falta medir cuánto tiempo cuestan (I5). |
| **H2** | La mayor caída ocurre entre SQL y cita | Nueva | Data muestra la mayor pérdida en SQL → cita. |
| **H3** | Muchos inscritos no saben que inician selección | Nueva | ≥ 3 de SEG3a lo mencionan espontáneamente. |
| **H4** | Dudas entre resolución y pago son por info ya enviada | Nueva | ≥ 3 de SEG2/SEG3b dicen haberla buscado. |
| **H5** | Al candidato le cuesta saber en qué punto está | Refor… | ≥ 3 candidatos lo mencionan sin sugerirlo. |
| **H6** | El precio frena a quienes quedan en "solo admitido" | Nueva | ≥ 2 de SEG3b lo mencionan sin sugerirlo. |

**Criterios y Screener:** Se incluyen personas que llegaron al menos a SQL en las convocatorias de referencia [PENDIENTE], hicieron los trámites ellas mismas y tienen proceso cerrado (cliente, rechazado o baja). Se excluyen procesos abiertos, Leads sin inscripción y entorno cercano del equipo. El screener recogerá máster, fecha, último paso realizado, situación actual, país, situación laboral, modalidad de pago, autoría de trámites, disponibilidad (30 min), permiso de grabación y canal de contacto.

### 4. Qué Necesitamos Averiguar (Incógnitas)

- **Prioridad Alta:** Por qué quien se inscribe no coge cita y qué creía hacer al registrarse (I1); en qué etapa y máster hay mayor caída según los datos (I2); qué dudas frenan el pago tras la admisión (I3); y qué cambios técnicos son viables en SharePoint y correos (I4).
- **Prioridad Media:** Cuánto tiempo consumen las tareas manuales y dudas (I5); qué información echa en falta el candidato antes y después de la entrevista (I6); qué control necesita conservar Admisiones (I7); y si los sistemas guardan fechas de cambio de estado para medir tiempos (I8).
- **Prioridad Baja:** Si el recorrido varía en el MBA o en candidatos internacionales (I9).

### 5. Muestra y Segmentación

Haremos entre 11 y 15 entrevistas a candidatos hasta alcanzar saturación de respuestas, mezclando másteres (incluido MBA), formas de pago y perfiles internacionales, y excluyendo al equipo y su entorno cercano.

| Segmento | Perfil | Muestra (n) | Prioridad / Estado |
|---|---|---|---|
| **SEG1 Admisiones** | Gestores de admisiones de máster y responsable del área | 3 | Hecho · SES01 (P01-P03) |
| **SEG1b Tecnología y Data** | Responsables de viabilidad técnica y extracción de datos | 1-2 | [PENDIENTE reunión] |
| **SEG3a Inscritos sin cita** | Se inscribieron (SQL) pero no agendaron entrevista | 4-5 | Prioridad 1 (mayor fuga) |
| **SEG3b Admitidos sin pago** | Admitidos o "solo admitidos" que no pagaron la reserva | 2-3 | Prioridad 2 |
| **SEG3c Rechazados** | Candidatos no admitidos | 1-2 | Prioridad 3 |
| **SEG2 Matriculados** | Pagaron la reserva (de al menos dos másteres, no solo MUX) | 4-5 | Prioridad 4 |

[PENDIENTE → Admisiones: confirmar si podemos contactar con candidatos que abandonaron y quién les escribe (L5). Bloquea #14].

### 6. Metodología, Equipo y Calendario

- **Metodología en 7 pasos:** (1) Encuadre con Admisiones ya realizado; (2) revisión de web, emails y dossier; (3) sesión viendo SharePoint, HubSpot y Excel en directo; (4) entrevistas cronológicas de 20-30 min con piloto previo; (5) petición de conversión y bajas a Data; (6) reunión con Tecnología; y (7) triangulación y puntuación de etapas según relevancia, frecuencia, impacto, confianza y viabilidad.
- **Equipo:** Neila y Bego llevan encuadre y brief (#13); Núria, Zamora y Catalina lideran guía, reclutamiento y entrevistas en parejas (#14); Catalina, Oscar y Carlos analizan datos (#15); y todo el equipo redacta el informe (#16). Los participantes se anonimizan (P01, P02...) y Miriam aprueba las PR.
- **Calendario:** Tras cerrar el brief y enviar dudas a Admisiones, el **Sprint 2** cubrirá guía, piloto, petición a Data, reunión con Tecnología y reclutamiento de SEG3a; el **Sprint 3** el resto de entrevistas y triangulación (atención a festivos de Navidad); y el **Sprint 4** el informe final.

## 7. Riesgos y Puntos Abiertos

- **Riesgos clave:** Dolores de candidatos aún sin validar directamente; dificultad para reclutar SEG3a por *ghosting*; dependencia de Marketing en la captación (D1); posible falta de fechas históricas por etapa en Data; y sesgos propios (alumnado EDEM/MUX) o de participación. Antes de entrevistar validaremos con Miriam los protocolos éticos y consentimientos separados (participar, grabar y citar).
- **Bloqueos pendientes:** Con **Admisiones**, confirmar validador final (P1), convocatorias de referencia (P2), entrega de slide de KPIs y Excel (P3), contacto con abandonos (L5) y reunión con Tecnología (L7). Con **Miriam**, criterios éticos y de grabación (L1-L4). Con **Data / Pedro**, autorización y formato de datos (L6).
