# Manual práctico de comandos Linux

**Proyecto:** Industrial Edge Monitor  
**Entorno:** Ubuntu 24.04 en WSL2  
**Objetivo:** referencia de terminal, desarrollo C/C++ y Python, Git, automatización y servicios.

> **Cómo leer los ejemplos:** ejecuta los comandos en una terminal Ubuntu. Las rutas relativas suponen que estás en `~/proyectos/industrial-edge-monitor`, salvo que se indique lo contrario. No copies a ciegas comandos que eliminan archivos, cambian permisos o afectan servicios. `sudo` requiere permisos administrativos.

## 0. Convenciones importantes

| Elemento | Significado | Ejemplo |
|---|---|---|
| `/` | Directorio raíz | `cd /` |
| `~` | Directorio personal | `cd ~` |
| `.` | Directorio actual | `find . -maxdepth 2` |
| `..` | Directorio padre | `cd ..` |
| `-` | Directorio anterior (con `cd`) | `cd -` |
| `*` | Comodín de nombres | `ls *.py` |
| `>` | Redirige y sobrescribe salida | `echo hola > notas.txt` |
| `>>` | Añade salida al final | `echo otra >> notas.txt` |
| `|` | Conecta salida de un comando con otro | `ls -la | less` |
| `&&` | Ejecuta siguiente comando solo si el anterior funcionó | `mkdir demo && cd demo` |
| `;` | Ejecuta el siguiente comando independientemente del resultado anterior | `pwd; date` |
| `'...'` | Comillas simples: contenido literal | `echo 'Hola $USER'` |
| `"..."` | Comillas dobles: permiten expandir variables | `echo "Hola $USER"` |

**Caso que ya resolviste:** `echo 'print("hola desde linux")' > software/python/main.py` conserva las comillas que necesita Python.

## 1. Ayuda y orientación

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `pwd` | Imprime la ruta actual. | `pwd` → muestra `/home/diego/proyectos/...`. |
| `whoami` | Muestra el usuario activo. | `whoami` → `diego`. |
| `hostname` | Muestra el nombre del equipo. | `hostname` → identifica el host. |
| `uname` | Información del kernel y arquitectura. | `uname -a` → versión del kernel, útil en WSL. |
| `cat /etc/os-release` | Identifica la distribución. | `cat /etc/os-release` → Ubuntu y versión. |
| `man` | Abre el manual de un comando. | `man ls` → pulsa `q` para salir. |
| `--help` | Muestra ayuda breve (muchos comandos). | `grep --help` → opciones de búsqueda. |
| `type` | Indica cómo interpreta Bash un nombre. | `type cd` → explica que `cd` es interno de Bash. |
| `which` | Busca un ejecutable en PATH. | `which python3` → ruta del intérprete. |
| `history` | Lista comandos anteriores. | `history` → revisa lo que ejecutaste. |
| `clear` | Limpia la pantalla visible. | `clear` → no elimina el historial. |

**Atajos:** `Tab` autocompleta; `Ctrl+C` interrumpe; `Ctrl+L` limpia pantalla; `Ctrl+R` busca en el historial; flecha arriba recupera comandos.

## 2. Navegación y archivos

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `ls` | Lista contenido. | `ls -lah` → incluye ocultos, tamaños legibles y permisos. |
| `cd` | Cambia de directorio. | `cd software/python` → entra usando ruta relativa. |
| `mkdir` | Crea directorios. | `mkdir -p tests/unit` → crea directorios intermedios. |
| `touch` | Crea archivo vacío o actualiza fecha. | `touch README.md` → crea el archivo si no existe. |
| `cp` | Copia archivos. | `cp README.md docs/README-copia.md` → conserva el original. |
| `cp -r` | Copia directorios recursivamente. | `cp -r docs docs-respaldo` → duplica la carpeta. |
| `mv` | Mueve o renombra. | `mv docs/notas.txt docs/apuntes.txt` → cambia nombre. |
| `rm` | Elimina archivos. | `rm docs/apuntes.txt` → **no suele haber papelera**. |
| `rmdir` | Elimina directorios vacíos. | `rmdir carpeta-vacia` → falla si contiene archivos. |
| `find` | Busca rutas y archivos. | `find . -maxdepth 3 -type f` → archivos hasta profundidad 3. |
| `file` | Detecta el tipo de un archivo. | `file software/python/main.py` → tipo de contenido. |
| `stat` | Muestra metadatos de archivos. | `stat README.md` → tamaño, fechas y permisos. |
| `realpath` | Convierte una ruta en absoluta. | `realpath README.md` → ubicación completa. |
| `du` | Mide espacio ocupado. | `du -sh .` → tamaño total del proyecto. |
| `df` | Muestra espacio en sistemas de archivos. | `df -h` → espacio disponible en unidades legibles. |

**Precaución:** evita `rm -rf` hasta dominar rutas y comodines; puede borrar directorios enteros sin confirmación.

## 3. Leer, editar y buscar texto

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `cat` | Imprime el contenido. | `cat README.md` → útil para archivos pequeños. |
| `less` | Lee contenido página por página. | `less README.md` → `q` para salir. |
| `head` | Muestra primeras líneas. | `head -n 5 datos.csv` → primeras cinco. |
| `tail` | Muestra últimas líneas. | `tail -n 20 app.log` → últimas veinte. |
| `tail -f` | Sigue nuevas líneas de un archivo. | `tail -f app.log` → monitoriza un log; `Ctrl+C` sale. |
| `echo` | Imprime texto o variables. | `echo "$HOME"` → muestra tu directorio personal. |
| `printf` | Imprime texto con formato controlado. | `printf 'valor=%d\n' 42` → imprime `valor=42`. |
| `nano` | Editor de terminal sencillo. | `nano README.md` → `Ctrl+O` guardar, `Ctrl+X` salir. |
| `grep` | Busca texto en líneas. | `grep -n 'ERROR' app.log` → muestra coincidencias y línea. |
| `grep -R` | Busca recursivamente en carpetas. | `grep -Rn 'TODO' firmware/` → tareas pendientes. |
| `wc` | Cuenta líneas, palabras o bytes. | `wc -l README.md` → número de líneas. |
| `sort` | Ordena líneas. | `sort nombres.txt` → orden alfabético. |
| `uniq` | Elimina duplicados consecutivos. | `sort nombres.txt | uniq` → valores únicos ordenados. |
| `cut` | Extrae campos delimitados. | `cut -d, -f1 datos.csv` → primera columna CSV simple. |
| `sed` | Transforma o selecciona líneas. | `sed -n '1,10p' README.md` → primeras diez líneas. |
| `tee` | Muestra y guarda salida. | `echo prueba | tee salida.txt` → pantalla y archivo. |
| `diff` | Compara archivos de texto. | `diff archivo1.txt archivo2.txt` → diferencias. |

**Nota:** `cut -d,` no interpreta correctamente CSV con comas entrecomilladas; para CSV real usa Python (`csv` o pandas).

## 4. Permisos, usuarios y paquetes

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `ls -l` | Muestra permisos y propietario. | `ls -l README.md` → interpreta `rw-r--r--`. |
| `chmod` | Cambia permisos. | `chmod u+x scripts/build.sh` → permite ejecutar al dueño. |
| `chown` | Cambia propietario (si autorizado). | `sudo chown "$USER":"$USER" archivo.txt` → recupera propiedad de archivo propio. |
| `id` | Muestra UID, GID y grupos. | `id` → consulta pertenencia a grupos. |
| `groups` | Lista grupos del usuario. | `groups` → comprueba membresías. |
| `sudo` | Ejecuta con privilegios elevados. | `sudo apt update` → solo cuando sea necesario. |
| `apt update` | Actualiza índice de paquetes. | `sudo apt update` → no instala actualizaciones. |
| `apt upgrade` | Actualiza paquetes instalados. | `sudo apt upgrade` → revisa los cambios antes de aceptar. |
| `apt install` | Instala paquetes. | `sudo apt install git build-essential` → Git y compiladores. |
| `apt search` | Busca paquetes disponibles. | `apt search cmake` → opciones relacionadas. |
| `apt show` | Muestra información de paquete. | `apt show git` → versión y descripción. |
| `dpkg -l` | Lista paquetes instalados. | `dpkg -l | grep git` → paquetes con ese nombre. |

**Consejo:** nunca ejecutes scripts desconocidos descargados de internet con `sudo` sin revisarlos.

## 5. Procesos, recursos y variables

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `ps` | Lista procesos. | `ps aux` → procesos de todos los usuarios. |
| `top` | Monitoriza procesos y CPU. | `top` → `q` para salir. |
| `pgrep` | Encuentra PID por nombre. | `pgrep -a python3` → procesos Python. |
| `kill` | Envía señales a un PID. | `kill -TERM 1234` → pide cierre ordenado al PID 1234 (ejemplo). |
| `jobs` | Lista trabajos de la shell. | `jobs` → tareas lanzadas desde esa terminal. |
| `free` | Uso de memoria. | `free -h` → RAM en unidades legibles. |
| `uptime` | Tiempo activo y carga. | `uptime` → tiempo encendido. |
| `date` | Fecha y hora. | `date -Is` → fecha ISO con zona horaria. |
| `env` | Muestra variables de entorno. | `env | grep PATH` → busca PATH. |
| `export` | Define variable para procesos hijos. | `export APP_ENV=dev` → variable para esa sesión. |
| `printenv` | Consulta variables. | `printenv HOME` → ruta personal. |
| `sleep` | Espera un tiempo. | `sleep 2` → pausa dos segundos. |
| `time` | Mide duración de un comando. | `time python3 software/python/main.py` → tiempo de ejecución. |

**Precaución:** no uses `kill -9` como primera opción: impide que el proceso cierre limpiamente.

## 6. Redes y diagnóstico

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `ip addr` | Muestra interfaces y direcciones. | `ip addr` → identifica IP de WSL. |
| `ip route` | Muestra rutas de red. | `ip route` → puerta de enlace predeterminada. |
| `ping` | Prueba conectividad ICMP. | `ping -c 4 1.1.1.1` → cuatro intentos; ICMP puede estar bloqueado. |
| `curl` | Realiza solicitudes HTTP. | `curl -I https://example.com` → solo cabeceras HTTP. |
| `ss` | Muestra sockets y puertos. | `ss -ltn` → puertos TCP en escucha. |
| `ssh` | Abre sesión remota segura. | `ssh usuario@servidor` → solo en equipos autorizados. |
| `scp` | Copia archivos mediante SSH. | `scp README.md usuario@servidor:~/` → copia remota autorizada. |
| `getent hosts` | Consulta resolución de nombres. | `getent hosts example.com` → direcciones resueltas. |

**WSL2:** algunas interfaces, direcciones y comportamientos de red difieren de un Ubuntu instalado directamente en hardware.

## 7. Git y GitHub

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `git --version` | Comprueba instalación. | `git --version` → versión disponible. |
| `git config` | Define identidad de commits. | `git config --global user.name "Tu Nombre"` → autor de commits. |
| `git init` | Crea repositorio local. | `git init` → ejecuta en la raíz del proyecto. |
| `git status` | Muestra archivos y cambios. | `git status` → qué falta preparar o guardar. |
| `git add` | Prepara cambios para commit. | `git add README.md` → añade ese archivo al staging. |
| `git commit` | Registra un conjunto de cambios. | `git commit -m "Add initial README"` → crea commit. |
| `git log` | Muestra historial. | `git log --oneline` → historial resumido. |
| `git diff` | Compara cambios sin preparar. | `git diff` → revisa modificaciones antes de `add`. |
| `git switch -c` | Crea y cambia de rama. | `git switch -c feature/telemetry` → nueva rama. |
| `git switch` | Cambia de rama. | `git switch main` → vuelve a `main` si existe. |
| `git merge` | Integra otra rama. | `git merge feature/telemetry` → integra en rama actual. |
| `git remote -v` | Lista remotos configurados. | `git remote -v` → comprueba URL de GitHub. |
| `git push` | Publica commits en remoto. | `git push -u origin main` → primera publicación de `main`. |
| `git pull` | Trae e integra cambios. | `git pull --ff-only` → actualiza sin merge no lineal. |
| `git clone` | Descarga repositorio. | `git clone URL_DEL_REPOSITORIO` → sustituye URL real. |

**Flujo sugerido:** `git status` → editar → `git diff` → `git add` → `git commit` → `git push`. Añade `.gitignore` para excluir compilaciones, `.venv/` y secretos. No subas contraseñas, claves ni archivos privados.

## 8. C y C++ en Linux

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `gcc --version` | Comprueba compilador C. | `gcc --version` → confirma instalación. |
| `gcc` | Compila código C. | `gcc -Wall -Wextra -std=c11 main.c -o main` → genera ejecutable `main`. |
| `g++` | Compila y enlaza C++. | `g++ -Wall -Wextra -std=c++17 main.cpp -o main` → ejecutable C++. |
| `./programa` | Ejecuta archivo del directorio actual. | `./main` → ejecuta binario compilado. |
| `make` | Ejecuta reglas de Makefile. | `make` → compila según el Makefile. |
| `cmake -S` | Configura proyecto CMake. | `cmake -S . -B build` → genera configuración en `build/`. |
| `cmake --build` | Compila proyecto configurado. | `cmake --build build` → construye ejecutables. |
| `ctest` | Ejecuta pruebas CTest configuradas. | `ctest --test-dir build --output-on-failure` → pruebas y errores. |
| `gdb` | Depura programas. | `gdb ./main` → usa `break main`, `run`, `next`, `quit`. |
| `ldd` | Muestra bibliotecas dinámicas. | `ldd ./main` → dependencias de un binario Linux. |

**Ejemplo rápido:** crea `main.c` con `printf`, compila con `gcc -g -Wall -Wextra main.c -o main` y ejecuta `./main`. `-g` incluye información útil para GDB.

## 9. Python y pruebas

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `python3 --version` | Comprueba Python. | `python3 --version` → versión instalada. |
| `python3 archivo.py` | Ejecuta un script. | `python3 software/python/main.py` → tu primer programa. |
| `python3 -m venv` | Crea entorno virtual. | `python3 -m venv .venv` → dependencias aisladas. |
| `source` | Ejecuta script en la shell actual. | `source .venv/bin/activate` → activa el entorno. |
| `python -m pip install` | Instala paquete en entorno activo. | `python -m pip install pytest` → instala pytest dentro del venv. |
| `python -m pytest` | Ejecuta pruebas. | `python -m pytest -q` → resumen breve de pruebas. |
| `deactivate` | Sale del entorno virtual. | `deactivate` → vuelve a Python del sistema. |

**Importante en Ubuntu 24.04:** utiliza entornos virtuales para paquetes de tus proyectos; evita instalar dependencias de proyecto con `sudo pip`.

## 10. Bash y automatización

| Construcción | Qué hace | Ejemplo y explicación |
|---|---|---|
| `#!/usr/bin/env bash` | Shebang para Bash. | Primera línea de `scripts/build.sh`. |
| `bash script.sh` | Ejecuta un script con Bash. | `bash scripts/build.sh` → no necesita bit ejecutable. |
| `chmod +x` | Permite ejecución directa. | `chmod u+x scripts/build.sh` → después `./scripts/build.sh`. |
| `set -e` | Sale al fallar un comando simple (con excepciones). | `set -e` → útil, pero hay que entender condiciones y tuberías. |
| `set -u` | Error al usar variable no definida. | `set -u` → detecta errores de nombres. |
| `set -o pipefail` | Detecta fallos en tuberías. | `set -o pipefail` → no solo importa el último comando. |
| `if` | Ejecuta según condición. | `if test -f README.md; then echo existe; fi` |
| `for` | Itera elementos. | `for f in *.md; do echo "$f"; done` |
| `$?` | Estado de salida anterior. | `echo "$?"` → `0` normalmente indica éxito. |
| `$(...)` | Sustitución de comando. | `fecha=$(date +%F)` → guarda fecha en variable. |
| `crontab -e` | Edita tareas programadas del usuario. | `crontab -e` → requiere aprender sintaxis cron. |

**Script mínimo seguro:**

```bash
#!/usr/bin/env bash
set -euo pipefail
cd "$HOME/proyectos/industrial-edge-monitor"
python3 software/python/main.py
```

## 11. Servicios, registros y Docker

| Comando | Qué hace | Ejemplo y explicación |
|---|---|---|
| `systemctl status` | Muestra estado de un servicio. | `systemctl status ssh` → si existe y systemd está activo. |
| `systemctl --user` | Gestiona servicios del usuario. | `systemctl --user status mi-servicio` → si está configurado. |
| `journalctl` | Consulta logs de systemd. | `journalctl --user -u mi-servicio -n 30` → últimas 30 entradas. |
| `docker --version` | Comprueba Docker CLI. | `docker --version` → versión del cliente. |
| `docker ps` | Lista contenedores activos. | `docker ps` → contenedores en ejecución. |
| `docker logs` | Muestra logs de contenedor. | `docker logs nombre_contenedor` → salida registrada. |
| `docker compose up -d` | Inicia servicios definidos en Compose. | `docker compose up -d` → requiere `compose.yaml` válido. |
| `docker compose down` | Detiene y retira recursos de Compose. | `docker compose down` → no elimina volúmenes nombrados salvo opciones adicionales. |

**Nota para WSL2:** systemd y Docker requieren una configuración compatible; verifica primero `ps -p 1 -o comm=`. Docker Desktop con integración WSL es una opción habitual. No supongas que un servicio permanece activo cuando Windows/WSL se detiene.

## 12. Ejercicios progresivos

### Nivel 1 — Terminal y archivos
1. Desde tu home, entra a `~/proyectos/industrial-edge-monitor` con una ruta absoluta y vuelve con `cd ~`.
2. Crea `docs/diario.txt` y añade tres líneas usando `>>`.
3. Encuentra todos los archivos `.py` con `find`.
4. Busca la palabra `Linux` dentro de `docs/` usando `grep`.
5. Explica la diferencia entre `echo "Hola $USER"` y `echo 'Hola $USER'`.

### Nivel 2 — Git
1. Inicializa Git en tu proyecto y crea un `.gitignore`.
2. Configura identidad Git y haz un primer commit del README.
3. Crea la rama `feature/simulator`.
4. Añade un archivo Python y revisa el diff antes de hacer commit.
5. Integra los cambios en la rama principal y explica el historial.

### Nivel 3 — Compilación
1. Escribe un programa C que imprima 10 mediciones ficticias.
2. Compílalo con `-Wall -Wextra -g` y corrige advertencias.
3. Separa funciones en `.c` y `.h`.
4. Crea un Makefile o proyecto CMake.
5. Usa GDB para detenerte en una función.

### Nivel 4 — Automatización y servicios
1. Crea un venv e instala pytest.
2. Escribe pruebas de tu simulador de telemetría.
3. Crea un script Bash que ejecute pruebas y guarde logs.
4. Configura CI en GitHub Actions para las pruebas.
5. Ejecuta un receptor MQTT de pruebas y documenta cómo diagnosticar su estado.

## 13. Checklist de buenas prácticas

- [ ] Sé en qué directorio estoy (`pwd`) antes de mover o borrar archivos.
- [ ] Comprendo la diferencia entre rutas absolutas y relativas.
- [ ] Reviso cambios con `git diff` antes de hacer commit.
- [ ] Nunca subo secretos a Git.
- [ ] Uso entornos virtuales para dependencias Python.
- [ ] Compilo C/C++ con advertencias activadas.
- [ ] Leo mensajes de error y registros antes de cambiar configuraciones.
- [ ] Evito usar `sudo` cuando no es necesario.
- [ ] Documenté en inglés cómo ejecutar y probar el proyecto.

---

**Referencia adicional:** `man bash`, `man find`, `man grep`, `git help`, `python3 --help`, documentación de Ubuntu, Git, Python, CMake y Docker. Este manual es una guía práctica, no un reemplazo de las páginas de manual oficiales.
