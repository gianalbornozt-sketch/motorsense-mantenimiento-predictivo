# MOTORSENSE
### Sistema de monitoreo y mantenimiento predictivo de motores eléctricos

**Universidad:** Universidad Nacional Mayor de San Marcos (UNMSM)  
**Facultad:** Facultad de Ingeniería Electrónica y Eléctrica (FIEE)  
**Curso:** Métodos Numéricos  
**Docente:** Josué Miranda  
**Año:** 2026

### Integrantes

- **Espinoza Quispe Anthony**
- **Albornoz Tamayo Gian Carlos**
- **Palomino Ccopa Khevyn Jahir**
- **Mendoza Sanchez Jose Fabian**

---

## 1. Introducción

**MOTORSENSE** es un proyecto académico enfocado en el desarrollo de un sistema inteligente de monitoreo y mantenimiento predictivo para motores eléctricos monofásicos.

El sistema permite supervisar el comportamiento de un motor mediante sensores que registran tres variables principales: vibración, temperatura y corriente eléctrica.

A través de un microcontrolador ESP32, los datos obtenidos son procesados y enviados mediante conexión Wi-Fi hacia un panel de monitoreo desarrollado en Python, donde se aplican algoritmos de aprendizaje automático y métodos numéricos para identificar condiciones anormales y analizar tendencias de funcionamiento.

El objetivo es facilitar la detección temprana de posibles anomalías y contribuir a un mantenimiento más oportuno del motor.

## 2. Materiales y componentes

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

## 3. Métodos matemáticos y computacionales empleados

MOTORSENSE integra métodos numéricos y algoritmos de aprendizaje automático para procesar las mediciones obtenidas de los sensores, analizar el comportamiento del motor y estimar posibles condiciones futuras.

### 3.1. Evaluación mediante umbrales

Este procedimiento permite comparar las mediciones de los sensores con valores de referencia para identificar el estado de funcionamiento del motor.

La clasificación se representa mediante la siguiente función:

$$
E(x)=
\begin{cases}
NORMAL, & x \leq U_a \\
WARNING, & U_a < x \leq U_c \\
CRITICAL, & x > U_c
\end{cases}
$$

Donde:

- x: valor medido por el sensor.
- Ua: umbral de advertencia.
- Uc: umbral crítico.
- E(x): estado identificado.

Este procedimiento se aplica a las variables monitoreadas para generar alertas cuando los valores superan los límites establecidos.

### 3.2. Regresión lineal por mínimos cuadrados

Se emplea el método de mínimos cuadrados para encontrar una recta que represente la tendencia de las mediciones obtenidas durante el funcionamiento del motor.

La ecuación general es:

$$
\hat{y}=a+bt
$$

Donde:

- ŷ: valor estimado.
- a: intercepto de la recta.
- b: pendiente.
- t: índice de tiempo o de observación.

**Cálculo de la pendiente:**

$$
b=
\frac{
n\sum t_i y_i-(\sum t_i)(\sum y_i)
}{
n\sum t_i^2-(\sum t_i)^2
}
$$

**Cálculo del intercepto:**

$$
a=\frac{\sum y_i-b\sum t_i}{n}
$$

Donde n representa la cantidad de observaciones utilizadas.

**Aplicación en MOTORSENSE:**

El procedimiento utiliza las últimas diez mediciones de cada variable. A partir de los datos registrados se calculan la pendiente y el intercepto, obteniendo una función matemática que representa la tendencia de la vibración, temperatura y corriente eléctrica.

Una pendiente positiva indica una tendencia creciente; una negativa representa una tendencia decreciente.

### 3.3. Extrapolación lineal

Una vez obtenida la ecuación mediante mínimos cuadrados, se utiliza para estimar valores posteriores al último dato registrado.

La expresión empleada es:

$$
\hat{y}_{n+k}=a+b(n+k)
$$

Donde:

- a: intercepto calculado.
- b: pendiente de la recta.
- n: última observación disponible.
- k: número de pasos futuros.
- ŷ: valor proyectado.

En MOTORSENSE se proyectan diez pasos futuros por variable.

Considerando un intervalo de adquisición de dos segundos:

$$
T=10\times 2=20\text{ segundos}
$$

De esta manera, el sistema obtiene una proyección aproximada de veinte segundos, permitiendo observar la posible evolución de las variables monitoreadas.

### 3.4. Algoritmo Random Forest

Random Forest es un método de aprendizaje automático supervisado que utiliza múltiples árboles de decisión para clasificar los datos.

En MOTORSENSE se emplea un modelo compuesto por 100 árboles de decisión, que analizan las siguientes variables de entrada:

$$
X=[V,T,I]
$$

Donde:

- V: vibración.
- T: temperatura.
- I: corriente eléctrica.

Cada árbol genera una clasificación individual. La decisión final se obtiene mediante votación mayoritaria.

La expresión matemática simplificada es:

$$
\hat{C}=\mathrm{Moda}(h_1(X),h_2(X),...,h_{100}(X))
$$

Donde:

- X: conjunto de variables de entrada.
- h1(X), h2(X), ..., h100(X): clasificaciones generadas por los árboles.
- 100: cantidad total de árboles del modelo.
- Ĉ: categoría final obtenida mediante la votación mayoritaria.

**Aplicación en MOTORSENSE:**

El algoritmo analiza simultáneamente las mediciones de vibración, temperatura y corriente eléctrica. Cada árbol genera una predicción sobre el estado del motor y posteriormente el modelo selecciona la categoría con mayor cantidad de votos.

El resultado final permite clasificar el funcionamiento del motor en tres estados:

- **NORMAL:** condiciones de funcionamiento normales.
- **WARNING:** presencia de condiciones de advertencia.
- **CRITICAL:** presencia de condiciones críticas.

### 3.5. Integración de los métodos

Los métodos matemáticos y computacionales trabajan conjuntamente para proporcionar información sobre el comportamiento del motor.

El proceso comprende:

1. Captura de las mediciones de los sensores.
2. Evaluación de los valores mediante umbrales.
3. Análisis de tendencias mediante mínimos cuadrados.
4. Proyección de valores futuros mediante extrapolación lineal.
5. Clasificación de las condiciones mediante Random Forest.
6. Presentación de los resultados en el panel de monitoreo.

## 4. Esquemático de conexiones

El esquemático representa la distribución y conexión de los componentes electrónicos que conforman el sistema MOTORSENSE.

Permite identificar la conexión del microcontrolador ESP32 con los sensores de vibración, temperatura y corriente, así como los elementos de visualización y alerta.

### Diagrama de conexiones

![Diagrama de conexiones de MOTORSENSE](imagenes/diagrama.png)

## 5. Comportamiento predictivo del sistema

El comportamiento predictivo de MOTORSENSE se basa en el análisis de las mediciones obtenidas durante el funcionamiento del motor.

Mediante el método de mínimos cuadrados se determina la tendencia de cada variable y posteriormente se aplica la extrapolación lineal para estimar su comportamiento futuro.

Por otro lado, Random Forest analiza las variables de entrada y genera una clasificación del estado operativo del motor.

La combinación de estos procedimientos permite identificar tendencias crecientes, observar posibles superaciones de los umbrales establecidos y reconocer condiciones que requieren atención.

### Representación del comportamiento predictivo

![Comportamiento predictivo de MOTORSENSE](imagenes/predictivo.png)

## 6. Implementación del prototipo

La implementación física de MOTORSENSE consiste en el montaje e integración de los componentes electrónicos mediante una protoboard, permitiendo establecer las conexiones entre el ESP32, los sensores y los dispositivos de señalización.

Esta etapa permite comprobar la adquisición de datos, el funcionamiento de los componentes y la integración del sistema de monitoreo.

### Montaje físico del circuito

![Implementación del prototipo MOTORSENSE](imagenes/protoboar.png)

## 7. Enlace web del proyecto

El código fuente, los esquemáticos, las imágenes y la documentación técnica de MOTORSENSE se encuentran disponibles en el siguiente repositorio:

**Repositorio oficial:**

[MotorSense – GitHub](https://github.com/gianalbornozt-sketch/motorsense-mantenimiento-predictivo)

---

**MOTORSENSE**

Sistema inteligente de monitoreo y mantenimiento predictivo de motores eléctricos.
