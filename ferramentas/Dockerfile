# Caixa de ferramentas da disciplina: JupyterLab com pandas, DuckDB e Spark
# (em modo local, dentro deste container). O aluno nao instala nada na maquina.
#
# UMA imagem so: o Spark roda como local[*] no proprio processo do driver, sem
# master nem workers. Assim cabe num notebook de 8 GB.
FROM python:3.11-slim-bookworm

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    TZ=America/Sao_Paulo \
    HOME=/tmp \
    MPLCONFIGDIR=/tmp/matplotlib \
    JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64 \
    PYSPARK_PYTHON=python3 \
    PYSPARK_DRIVER_PYTHON=python3 \
    PYTHONPATH=/app

# O Spark precisa de um Java. O openjdk-17-jre-headless e o que o Spark 3.5 pede.
RUN apt-get update \
 && apt-get install -y --no-install-recommends openjdk-17-jre-headless curl procps \
 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# O Spark (via Java) exige que o usuario do container tenha nome e HOME. Os
# containers rodam com o SEU usuario (os arquivos salvos ficam seus): damos um
# nome e um HOME a esse UID, senao o gateway do PySpark nao sobe.
ARG UID=1000
ARG GID=1000
RUN (getent group "$GID" || groupadd -g "$GID" aluno) \
 && (getent passwd "$UID" || useradd -o -u "$UID" -g "$GID" -d /tmp -M -s /bin/bash aluno)

WORKDIR /app
EXPOSE 8888 4040
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser", \
     "--IdentityProvider.token=", "--ServerApp.password=", \
     "--ServerApp.root_dir=/app", "--LabApp.default_url=/lab/tree/notebooks"]
