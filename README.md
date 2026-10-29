<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:007ACC,100:5DADE2&height=260&section=header&text=Armonizador%20de%20Horarios&desc=Bienvenidos%20usuarios%20a%20mi%20proyecto&fontSize=43&fontColor=ffffff&descSize=18&fontAlignY=38&descAlignY=58&animation=fadeIn"/>

<p align="justify">Este proyecto, llamado <b>armonizador de horarios</b>, fue desarrollado en <b>python</b> como un ejercicio práctico para fortalecer la lógica de programación mediante la creación de un sistema de gestión de horarios desde la consola. El programa cuenta con un menú principal de seis opciones que permite <b>registrar, editar, eliminar, buscar y listar horarios</b>, además de finalizar la ejecución. Cada horario almacena información como la actividad, el día de la semana, la hora de inicio, la hora de finalización, el lugar, el responsable, el estado y las observaciones. Para organizar estos datos, se utilizan nueve listas relacionadas que mantienen la información de cada horario mediante una misma posición. Durante su desarrollo se aplicaron conceptos fundamentales de programación, como variables, listas, estructuras condicionales, ciclos repetitivos, contadores, búsqueda de registros y selección aleatoria. Además, el programa incorpora estadísticas que permiten conocer la cantidad de horarios según su estado y su distribución por día de la semana. Este proyecto permite poner en práctica los conocimientos adquiridos en python y sirve como base para desarrollar sistemas de planificación y organización de actividades más avanzados.</p>

<h2 align="center">⚙️ Funcionamiento del menú principal</h2>

### ➕ Registrar horario

<p align="justify">La opción <b>1) registrar horario</b> permite registrar una nueva actividad dentro del sistema. Antes de realizar el registro, el programa comprueba si la lista <b>ids</b> está vacía mediante la condición <b>len(ids) == 0</b>. Si no existen horarios registrados, asigna el identificador <b>1</b> a la nueva actividad mediante la variable <b>id_horario</b>. En caso contrario, calcula el siguiente identificador sumando uno al último ID almacenado mediante la expresión <b>ids[-1] + 1</b>. Después, solicita el <b>nombre de la actividad, día de la semana, hora de inicio, hora de finalización, lugar, responsable, estado y observación</b>. Los datos se almacenan en sus respectivas listas mediante el método <b>append()</b>, manteniendo la correspondencia entre las posiciones de los registros. Finalmente, muestra el mensaje <b>"horario registrado correctamente."</b> y presenta el identificador asignado. El código no establece una capacidad máxima para los horarios ni valida el formato de las horas introducidas.</p>

### ✏️ Editar horario

<p align="justify">La opción <b>2) editar horario</b> permite modificar la información de un horario registrado. Primero, el programa comprueba si existen registros almacenados mediante la condición <b>len(ids) == 0</b>. Si no hay horarios registrados, muestra el mensaje <b>"no existen horarios registrados."</b>. En caso contrario, utiliza un ciclo <b>for</b> para mostrar una lista con el identificador, la actividad, el día y las horas de cada horario. Después, solicita el identificador que se desea editar mediante la variable <b>id_buscar</b> y comprueba si existe en la lista <b>ids</b>. Si lo encuentra, utiliza <b>ids.index(id_buscar)</b> para obtener la posición del registro y muestra sus datos actuales. A continuación, solicita los nuevos valores de la actividad, el día, la hora de inicio, la hora de finalización, el lugar, el responsable, el estado y la observación, actualizando directamente los elementos de las listas correspondientes. El identificador original se conserva. Finalmente, muestra el mensaje <b>"horario actualizado correctamente."</b>. Si el identificador no existe, presenta el mensaje <b>"id no encontrada."</b>.</p>

### 🗑️ Eliminar horario

<p align="justify">La opción <b>3) eliminar horario</b> permite eliminar un horario registrado mediante su identificador. Antes de comenzar, el programa comprueba si existen horarios almacenados. Si la lista <b>ids</b> está vacía, muestra el mensaje <b>"no existen horarios registrados."</b>. Si hay registros disponibles, utiliza un ciclo <b>for</b> para presentar una lista con el identificador, la actividad y el día de cada horario. Después, solicita el ID que se desea eliminar y comprueba si se encuentra en la lista <b>ids</b>. Si existe, obtiene su posición mediante <b>ids.index(id_buscar)</b> y muestra los datos del horario seleccionado. A continuación, solicita una confirmación mediante la pregunta <b>"¿desea eliminar este horario? (s/n): "</b>. Si la respuesta convertida a mayúsculas mediante <b>respuesta.upper()</b> es igual a <b>"S"</b>, el programa elimina la posición correspondiente de las nueve listas utilizando <b>pop(posicion)</b>. De esta manera, se eliminan conjuntamente el identificador y todos los datos asociados al horario. Finalmente, muestra el mensaje <b>"horario eliminado correctamente."</b>. Si el usuario no confirma la operación, presenta el mensaje <b>"el horario no fue eliminado."</b>. Si el identificador no existe, informa mediante el mensaje <b>"id no encontrada."</b>.</p>

### 🔎 Buscar horario

<p align="justify">La opción <b>4) buscar horario</b> permite localizar un horario mediante su identificador. Primero, el programa comprueba si existen registros almacenados. Si no hay horarios, muestra el mensaje <b>"no existen horarios registrados."</b>. En caso contrario, solicita el identificador que se desea buscar y comprueba si está presente en la lista <b>ids</b>. Cuando encuentra una coincidencia, utiliza <b>ids.index(id_buscar)</b> para obtener la posición correspondiente y mostrar la información completa del horario. Los datos presentados incluyen el <b>ID, actividad, día, hora de inicio, hora de finalización, lugar, responsable, estado y observación</b>. Si el identificador introducido no corresponde a ningún registro, el programa muestra el mensaje <b>"id no encontrada."</b>. Esta función permite consultar individualmente la información almacenada sin modificar el horario.</p>

### 📋 Lista de datos

<p align="justify">La opción <b>5) lista de datos</b> permite visualizar los horarios registrados y consultar estadísticas generales sobre su organización. Primero, el programa comprueba si existen horarios almacenados. Si no hay registros, muestra el mensaje <b>"no existen horarios registrados."</b>. En caso contrario, inicializa los contadores <b>programados, en_curso, finalizados, lunes, martes, miercoles, jueves, viernes, sabado y domingo</b> con el valor <b>0</b>. Después, utiliza un ciclo <b>for</b> para recorrer los horarios y mostrar el identificador, la actividad, el día, las horas y el estado de cada registro. Durante el recorrido, compara los estados mediante el método <b>lower()</b> para contabilizar los horarios programados, en curso y finalizados. También identifica los días de la semana y contempla las variantes con y sin tilde para <b>miércoles</b> y <b>sábado</b>. Al finalizar el recorrido, muestra las estadísticas con la cantidad total de horarios y los conteos correspondientes a cada estado y día. Finalmente, utiliza <b>random.randint(0, len(ids) - 1)</b> para seleccionar aleatoriamente una posición de las listas y presenta todos los datos del horario elegido. Esta opción reúne la consulta general de registros, el análisis estadístico y la selección aleatoria de una actividad.</p>

### 🚪 Salir del menú principal

<p align="justify">La opción <b>6) salir</b> permite finalizar la ejecución del programa. Cuando el usuario selecciona esta opción, se muestra el mensaje <b>"gracias por utilizar el armonizador de horarios."</b>. El menú principal se encuentra dentro de una estructura repetitiva <b>while True</b>, que mantiene el programa en funcionamiento mientras se ejecutan las diferentes operaciones. Para finalizar el ciclo, la opción de salida utiliza la instrucción <b>break</b>, que interrumpe la repetición y permite terminar la ejecución del programa. De esta manera, el usuario puede registrar, editar, eliminar, buscar y consultar horarios antes de salir del sistema.</p>

<h2 align="center">🧠 Temas aplicados en el proyecto</h2>

### 📦 Variables

<p align="justify">En este proyecto se utilizan variables para almacenar la opción seleccionada en el menú, asignar identificadores, recibir los datos de cada horario, localizar registros, controlar las estadísticas y seleccionar una actividad aleatoria. Cada variable cumple una función específica dentro de las operaciones del sistema y permite organizar la información procesada durante la ejecución del programa.</p>

🔢 **Opcion:** Almacena la opción seleccionada por el usuario en el menú principal.

🆔 **Id_horario:** Almacena el identificador asignado al nuevo horario durante el registro.

🔎 **Id_buscar:** Almacena el identificador introducido por el usuario para localizar un horario durante las operaciones de edición, eliminación y búsqueda.

📍 **Posicion:** Representa la posición del horario encontrado o seleccionado dentro de las listas.

📝 **Actividad:** Almacena el nombre de la actividad que se registra.

📅 **Dia:** Almacena el día de la semana correspondiente al horario.

🕒 **Hora_inicio y hora_fin:** Almacenan las horas de inicio y finalización de la actividad.

📌 **Lugar:** Almacena el lugar donde se realizará la actividad.

👤 **Responsable:** Almacena el nombre o la identificación de la persona responsable de la actividad.

📊 **Estado:** Almacena el estado indicado para el horario, como programado, en curso o finalizado.

📄 **Observacion:** Almacena las observaciones adicionales relacionadas con la actividad.

🔄 **Programados, en_curso y finalizados:** Son contadores utilizados para calcular la cantidad de horarios según su estado.

📆 **Lunes, martes, miercoles, jueves, viernes, sabado y domingo:** Son contadores que registran la cantidad de horarios correspondientes a cada día de la semana.

🎲 **I:** Funciona como contador en los ciclos <b>for</b> que recorren los horarios registrados.

### 🗃️ Listas

<p align="justify">En este proyecto se utilizan nueve listas relacionadas para almacenar los datos de los horarios registrados. Cada lista contiene un tipo específico de información y utiliza la misma posición para representar los datos correspondientes a una misma actividad. Por ejemplo, los datos de un horario ubicado en la posición <b>0</b> se encuentran distribuidos entre <b>ids[0], actividades[0], dias[0], horas_inicio[0], horas_fin[0], lugares[0], responsables[0], estados[0]</b> y <b>observaciones[0]</b>. Esta organización permite recorrer, consultar, modificar y eliminar registros manteniendo la correspondencia entre sus datos.</p>

🆔 **Ids:** Almacena los identificadores de los horarios registrados.

📝 **Actividades:** Almacena los nombres de las actividades programadas.

📅 **Dias:** Almacena los días de la semana correspondientes a cada horario.

🕒 **Horas_inicio:** Almacena las horas de inicio de las actividades.

🕓 **Horas_fin:** Almacena las horas de finalización de las actividades.

📍 **Lugares:** Almacena los lugares donde se desarrollarán las actividades.

👤 **Responsables:** Almacena los responsables de cada actividad.

📊 **Estados:** Almacena los estados de los horarios.

📄 **Observaciones:** Almacena las observaciones adicionales de cada horario.

### 🔀 Estructuras condicionales

<p align="justify">En este proyecto se utilizan las estructuras <b>if, elif y else</b> para controlar las operaciones del menú y determinar las acciones que debe ejecutar el programa según las condiciones de cada registro. Estas estructuras permiten comprobar si existen horarios almacenados, determinar si un identificador está presente en la lista, decidir si se elimina un horario a partir de la confirmación del usuario, clasificar los estados y contar los registros correspondientes a cada día de la semana. También permiten mostrar mensajes diferentes cuando una operación se realiza correctamente, cuando no se encuentra un identificador o cuando se selecciona una opción no válida.</p>

### 🔄 Estructuras repetitivas

<p align="justify">En este proyecto se utilizan los ciclos <b>while</b> y <b>for</b>. El ciclo <b>while True</b> mantiene activo el menú principal y permite ejecutar repetidamente las operaciones hasta que el usuario selecciona la opción de salida, que utiliza <b>break</b> para finalizar el ciclo. Por su parte, los ciclos <b>for</b> recorren las listas para mostrar los horarios registrados y presentar sus datos principales durante las operaciones de edición y eliminación. También permiten recorrer los registros de la opción de lista de datos para calcular las estadísticas correspondientes a los estados y los días de la semana.</p>

### 🎯 Estructura de selección del menú

<p align="justify">El menú principal utiliza una estructura condicional compuesta por <b>if, elif y else</b> para evaluar el valor almacenado en la variable <b>opcion</b>. Cada condición representa una de las seis operaciones disponibles: <b>registrar horario, editar horario, eliminar horario, buscar horario, lista de datos y salir</b>. Cuando el usuario introduce una opción válida, se ejecuta el bloque de instrucciones correspondiente. Si el valor introducido no coincide con ninguna de las opciones definidas, el programa ejecuta el bloque <b>else</b> y muestra el mensaje <b>"opción no válida."</b>. Esta estructura permite organizar las funciones del programa y dirigir la ejecución hacia la operación seleccionada.</p>

### 🔢 Organización y acceso a las listas

<p align="justify">Las listas se inicializan vacías y crecen dinámicamente a medida que se registran nuevos horarios. El programa utiliza <b>len(ids)</b> para comprobar la cantidad de registros existentes y determinar si es posible realizar las operaciones que requieren información almacenada. Para localizar un horario, utiliza el operador <b>in</b> para comprobar si un identificador existe y el método <b>index()</b> para obtener su posición. Los métodos <b>append()</b> y <b>pop()</b> permiten agregar y eliminar los datos de las listas correspondientes, manteniendo la relación entre los identificadores y la información de cada horario.</p>

### 🔄 Gestión y reorganización de registros

<p align="justify">La gestión de los registros se realiza mediante las operaciones de registro, edición y eliminación. Durante el registro, el programa agrega los datos al final de cada lista utilizando <b>append()</b>. En la edición, modifica directamente los valores de las listas en la posición identificada, conservando el ID original. En la eliminación, utiliza <b>pop(posicion)</b> en las nueve listas para retirar los datos del horario seleccionado. Al eliminar un elemento, Python reorganiza automáticamente las posiciones de los elementos restantes dentro de cada lista. El programa no necesita desplazar manualmente los registros mediante un ciclo adicional, ya que esta reorganización se realiza mediante el comportamiento propio de las listas.</p>

### 🔢 Contadores y estadísticas

<p align="justify">El programa utiliza contadores para calcular la cantidad de horarios según su estado y su día de la semana. Antes de recorrer los registros, inicializa las variables estadísticas con el valor <b>0</b>. Durante el ciclo <b>for</b>, incrementa los contadores correspondientes cuando encuentra coincidencias con los estados <b>programado, en curso y finalizado</b>, o con los días de lunes a domingo. Las comparaciones de texto utilizan el método <b>lower()</b> para reconocer diferencias entre mayúsculas y minúsculas. Al finalizar el recorrido, los valores acumulados se muestran en pantalla para ofrecer una visión general de la distribución de los horarios registrados.</p>

### 🎲 Selección aleatoria

<p align="justify">La selección aleatoria se implementa mediante el módulo <b>random</b>, importado al inicio del programa. En la opción <b>5) lista de datos</b>, la instrucción <b>random.randint(0, len(ids) - 1)</b> genera una posición aleatoria dentro del rango de índices válidos de las listas. La posición obtenida se almacena en la variable <b>posicion</b> y se utiliza para mostrar todos los datos del horario seleccionado. Esta operación se realiza únicamente cuando existen horarios registrados, ya que la opción comprueba previamente si la lista <b>ids</b> está vacía.</p>

<h2 align="center">¿Cómo se implementaron las operaciones crud en el proyecto?</h2>

<p align="justify">Las operaciones <b>crud</b> se implementaron mediante las opciones del menú principal, permitiendo administrar los horarios registrados. La operación <b>crear</b> corresponde a <b>registrar horario</b>, donde se introducen los datos de una nueva actividad y se almacenan en las nueve listas. La operación <b>leer</b> se realiza mediante las opciones <b>buscar horario</b> y <b>lista de datos</b>, que permiten consultar los registros individualmente o visualizar la información general y sus estadísticas. La operación <b>actualizar</b> corresponde a <b>editar horario</b>, donde se modifican los datos de una actividad existente sin cambiar su identificador. Finalmente, la operación <b>eliminar</b> se realiza mediante la opción <b>eliminar horario</b>, que solicita confirmación y utiliza <b>pop(posicion)</b> para retirar los datos correspondientes de las listas. Estas operaciones permiten gestionar la información almacenada temporalmente durante la ejecución del programa.</p>

<h2 align="center">Diagrama de flujo del proyecto</h2>

<img src="./armonizador_de_horarios.png" alt="diagrama de flujo de armonizador de horarios" width="100%">

<h2 align="center">🛡️ Validaciones del programa</h2>

### 📭 No existen horarios registrados

<p align="justify">Esta comprobación se utiliza en las opciones de <b>editar, eliminar, buscar y lista de datos</b>. El programa verifica si la lista <b>ids</b> está vacía mediante la condición <b>len(ids) == 0</b>. Si no existen horarios registrados, muestra el mensaje <b>"no existen horarios registrados."</b> y evita continuar con la operación correspondiente. Esta comprobación permite controlar las operaciones que necesitan información previamente almacenada.</p>

### ❌ Identificador no encontrado

<p align="justify">Esta comprobación se utiliza durante las operaciones de <b>editar, eliminar y buscar horario</b>. El programa solicita el identificador y comprueba si está presente en la lista <b>ids</b> mediante el operador <b>in</b>. Si encuentra el ID, utiliza <b>ids.index(id_buscar)</b> para obtener la posición del registro y continuar con la operación. Si el identificador no existe, muestra el mensaje <b>"id no encontrada."</b>. Esta comprobación evita realizar cambios o eliminar registros utilizando identificadores que no se encuentran almacenados.</p>

### ⚠️ Confirmación de eliminación

<p align="justify">Esta comprobación se utiliza en la opción <b>eliminar horario</b> para solicitar autorización antes de retirar un registro. Después de mostrar los datos del horario seleccionado, el programa solicita una respuesta y compara el resultado de <b>respuesta.upper()</b> con el valor <b>"S"</b>. Si coinciden, elimina los datos de las nueve listas y muestra el mensaje <b>"horario eliminado correctamente."</b>. Si la respuesta es diferente, conserva el horario y muestra el mensaje <b>"el horario no fue eliminado."</b>. De esta manera, se evita eliminar un registro sin recibir la confirmación esperada.</p>

### 📊 Control de los estados y días

<p align="justify">Durante la opción <b>lista de datos</b>, el programa utiliza condiciones para clasificar los horarios según sus estados y días de la semana. Los estados se comparan mediante <b>lower()</b>, reconociendo las variantes de mayúsculas y minúsculas de los valores <b>programado, en curso y finalizado</b>. Para los días <b>miércoles</b> y <b>sábado</b>, también se contemplan las formas con y sin tilde. Los valores que no coinciden con las alternativas definidas no incrementan los contadores correspondientes, aunque sus horarios continúan apareciendo en la lista general. Estas comprobaciones permiten obtener las estadísticas a partir de los textos almacenados, pero no impiden registrar estados o días escritos de otras maneras.</p>

### ⚠️ Conversión de valores numéricos

<p align="justify">En las opciones de <b>editar, eliminar y buscar horario</b>, el programa utiliza <b>int(input(...))</b> para convertir el identificador introducido a un número entero. Si el usuario escribe un valor que no puede convertirse a entero, Python puede generar un error y detener la ejecución del programa. El código actual no incorpora bloques <b>try y except</b> para controlar esta situación. Asimismo, las horas se almacenan como texto y no se comprueba que tengan un formato válido ni que la hora de finalización sea posterior a la hora de inicio.</p>

### ⚠️ Opción no válida

<p align="justify">El menú principal incluye una estructura <b>else</b> que se ejecuta cuando el valor introducido no coincide con las opciones comprendidas entre <b>1</b> y <b>6</b>. En ese caso, el programa muestra el mensaje <b>"opción no válida."</b> y vuelve al menú principal, debido a que el ciclo <b>while True</b> continúa ejecutándose. Esta comprobación permite responder a las opciones de menú que no están definidas, aunque no controla los errores que puedan producirse al introducir valores incorrectos en las operaciones que requieren conversiones numéricas.</p>

<h2 align="center">🎯 Objetivo del proyecto</h2>

<p align="justify">El objetivo principal de este proyecto es fortalecer la <b>lógica de programación</b> mediante el desarrollo de un sistema de gestión de horarios en <b>python</b>. A través de su construcción se busca aplicar los conocimientos adquiridos sobre variables, listas, estructuras condicionales, ciclos repetitivos, búsqueda de registros, contadores y selección aleatoria, integrándolos para resolver un problema de organización de actividades. Además, el proyecto permite comprender cómo registrar, consultar, modificar y eliminar información, así como obtener estadísticas sobre los estados y los días de la semana de los horarios almacenados. De esta manera, se establece una base para desarrollar sistemas de planificación más completos utilizando otros lenguajes y tecnologías.</p>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:007ACC,100:5DADE2&height=110&section=footer&text=%C2%A9%202026%20%7C%20L%C3%B3gica%20de%20programaci%C3%B3n%20hecha%20en%20python%20%7C%20armonizador%20de%20horarios&fontSize=14&fontColor=FFFFFF&fontAlignY=87.5"/>