# airflow_databricks

## Getting started

This project demonstrates how to use **Apache Airflow** to orchestrate **Databricks jobs** locally on macOS. The setup uses Python 3.8 with `pipenv` for environment isolation and addresses common macOS compatibility issues.

### Prerequisites

- macOS (Intel or Apple Silicon) (Adapt to your env : linux, windows, etc)
- Python 3.8
- pipenv
- Databricks workspace and personal access token

### Installation and Setup

#### 1 **Create project directory and virtual environment with pipenv**

```bash
mkdir airflow
cd airflow
pipenv --python 3.8
pipenv shell
export AIRFLOW_HOME=$(pwd)
```

#### 2 **Install Airflow dependencies**

```bash
pip install apache-airflow==2.6.1
```

#### 3 Errors to handle

- Pendulum 3.x with Airflow 2.6.1
  - Error :

  ```bash
  TypeError: 'module' object is not callable
  File ".../airflow/settings.py", line 51, in <module>
      TIMEZONE = pendulum.tz.timezone("UTC")
  ```

  - Cause: Airflow 2.6.x is not compatible with pendulum ≥3.0.
  - Fix: Downgrade to pendulum<3 (e.g., 2.1.2).

  - Solution:

  ```bash
  pip install pendulum==2.1.2
  ```

- Pydantic 2.x with Airflow 2.6.1
  - Error :

  ```bash
  pydantic.errors.PydanticUserError: A non-annotated attribute was detected: `dag_id = <class 'str'>`.
  ```

  - Cause: Airflow 2.6.x is compatible only with pydantic <2.
  - Fix: Ensure pydantic<2 is installed (e.g., 1.10.26).
  - Solution:

  ```bash
  pip install pydantic==1.10.26
  ```

- Flask-Session version mismatch
  - Error :

  ```bash
  ModuleNotFoundError: No module named 'flask_session.sessions'
  ```

  - Cause: Airflow 2.6.1 requires flask-session >= 0.4.0, but older versions installed (0.3.x).
  - Fix: Upgrade to flask-session>=0.4.0.
  - Solution:

  ```bash
  pip install Flask-Session==0.4.0
  ```

- Connexion missing / dependency error
  - Error:

  ```bash
  ModuleNotFoundError: No module named 'connexion.decorators.validation'
  ```

  - Cause: connexion package not installed or mismatched version required by Airflow webserver.
  - Fix: Install connexion>=2 (pip install connexion[swagger-ui]).
  - Solution:

  ```bash
  pip install "connexion<3"
  ```

- Databricks provider installation fails due to google-re2
  - Error:

  ```bash
  fatal error: 'absl/strings/string_view.h' file not found
  error: command '/usr/bin/clang++' failed with exit code 1
  ```

  - Cause: On macOS M1/M2, google-re2 fails to build from source due to missing Abseil C++ headers.
  - Fix: Install a compatible version of the Databricks provider: apache-airflow-providers-databricks<5.
  - Solution:

  ```bash
  pip install apache-airflow-providers-databricks<5
  ```

  - Check :

  ```bash
  airflow providers list
  ```

  - Example of expected output:

  ```bash
  package_name                        | description                                                                 | version
  ====================================+=============================================================================+========
  apache-airflow-providers-common-sql | Common SQL Provider https://en.wikipedia.org/wiki/SQL                       | 1.12.0 
  apache-airflow-providers-databricks | Databricks https://databricks.com/                                          | 4.7.0  
  apache-airflow-providers-ftp        | File Transfer Protocol (FTP) https://tools.ietf.org/html/rfc114             | 3.8.0  
  apache-airflow-providers-http       | Hypertext Transfer Protocol (HTTP) https://www.w3.org/Protocols/            | 4.10.1 
  apache-airflow-providers-imap       | Internet Message Access Protocol (IMAP) https://tools.ietf.org/html/rfc3501 | 3.5.0  
  apache-airflow-providers-sqlite     | SQLite https://www.sqlite.org/                                              | 3.7.1  
  ```
