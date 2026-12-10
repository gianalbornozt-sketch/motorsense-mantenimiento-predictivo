# MOTORSENSE
### Sistema de monitoreo y mantenimiento predictivo de motores eléctricos

## 1. Introducción

**MOTORSENSE** es un proyecto académico enfocado en el desarrollo de un sistema inteligente de monitoreo y mantenimiento predictivo para motores eléctricos monofásicos.

El sistema permite supervisar el comportamiento de un motor mediante sensores que registran tres variables principales: vibración, temperatura y corriente eléctrica.

A través de un microcontrolador ESP32, los datos obtenidos son procesados y enviados mediante conexión Wi-Fi hacia un panel de monitoreo desarrollado en Python, donde se aplican algoritmos de aprendizaje automático y métodos numéricos para identificar condiciones anormales y analizar tendencias de funcionamiento.

El objetivo es facilitar la detección temprana de posibles anomalías y contribuir a un mantenimiento más oportuno del motor.

## 2. Integrantes

Proyecto desarrollado por:

- **Espinoza Quispe Anthony**
- **Albornoz Tamayo Gian Carlos**
- **Palomino Ccopa Khevyn Jahir**
- **Mendoza Sanchez Jose Fabian**

## 3. Materiales y componentes

Para la implementación del prototipo se utilizaron los siguientes componentes:

| Componente | Función |
|---|---|
| ESP32 | Procesamiento y comunicación inalámbrica. |
| Sensor SW-420 | Detección de vibraciones. |
| Sensor LM35 | Medición de temperatura. |
| Sensor ACS712 (5 A) | Medición de corriente eléctrica. |
| Pantalla LCD 16×2 I2C | Visualización de información. |
| LED verde | Indicador de estado normal. |
| LED amarillo | Indicador de advertencia. |
| LED rojo | Indicador de estado crítico. |
| Buzzer piezoeléctrico | Generación de alertas sonoras. |
| Protoboard y cables jumper | Conexión de los componentes. |
| Motor AC monofásico | Equipo sometido a monitoreo. |

### Materiales utilizados

![Materiales y componentes de MOTORSENSE](imagenes/materiales.png)

## 4. Métodos empleados

El proyecto integra diferentes métodos matemáticos y computacionales para analizar las mediciones obtenidas por los sensores.

### 4.1. Evaluación mediante umbrales

Permite comparar las mediciones con límites establecidos para identificar tres estados de funcionamiento:

- **NORMAL:** funcionamiento dentro de los parámetros establecidos.
- **WARNING:** detección de valores que superan los límites de advertencia.
- **CRITICAL:** detección de valores que superan los límites críticos.

### 4.2. Random Forest

Se utiliza un algoritmo de aprendizaje automático supervisado compuesto por 100 árboles de decisión. Analiza las variables de vibración, temperatura y corriente para clasificar el estado de funcionamiento del motor.

### 4.3. Regresión lineal por mínimos cuadrados

Permite analizar la tendencia de las variables mediante el ajuste de una recta matemática a las últimas diez mediciones de cada sensor.

### 4.4. Extrapolación lineal

A partir de la recta calculada se proyectan diez valores futuros por variable. Considerando un intervalo de adquisición de dos segundos, se obtiene un horizonte aproximado de veinte segundos.

## 5. Esquemático de conexiones

El esquemático representa la distribución y conexión de los componentes electrónicos que conforman el sistema MOTORSENSE.

Permite identificar la conexión del microcontrolador ESP32 con los sensores de vibración, temperatura y corriente, así como los elementos de visualización y alerta.

### Diagrama de conexiones

![Diagrama de conexiones de MOTORSENSE](imagenes/diagrama.png)

## 6. Comportamiento predictivo del sistema

El comportamiento predictivo de MOTORSENSE se basa en el análisis de las mediciones obtenidas durante el funcionamiento del motor.

El sistema utiliza el algoritmo Random Forest para clasificar las condiciones de operación y la regresión lineal por mínimos cuadrados para identificar las tendencias de las variables monitoreadas.

Mediante la extrapolación lineal se estiman diez valores futuros, permitiendo observar cómo podrían evolucionar la vibración, la temperatura y la corriente eléctrica en los siguientes segundos.

Este proceso permite anticipar posibles condiciones de advertencia o riesgo, proporcionando información que contribuye a la toma de decisiones para el mantenimiento preventivo.

### Representación del comportamiento predictivo

![Comportamiento predictivo de MOTORSENSE](imagenes/predictivo.png)

## 7. Implementación del prototipo

La implementación física de MOTORSENSE consiste en el montaje e integración de los componentes electrónicos mediante una protoboard, permitiendo establecer las conexiones entre el ESP32, los sensores y los dispositivos de señalización.

Esta etapa permite comprobar la adquisición de datos, el funcionamiento de los componentes y la integración del sistema de monitoreo.

### Montaje físico del circuito

![Implementación del prototipo MOTORSENSE](imagenes/protoboar.png)

---

**MOTORSENSE**

Sistema inteligente de monitoreo y mantenimiento predictivo de motores eléctricos.

Proyecto académico desarrollado para el curso de Métodos Numéricos.
