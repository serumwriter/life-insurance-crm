
PROJECT_DIR=~/CRM_Project && \
mkdir -p "$PROJECT_DIR/python311" && \
export PATH="$PROJECT_DIR/python311/bin:$PATH" && \
if ! command -v python3.11 &>/dev/null; then \
  echo "Python 3.11 not found, installing via Homebrew..."; \
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"; \
  if [[ $(uname -m) == "arm64" ]]; then \
    arch -arm64 brew install python@3.11; \
  else \
    arch -x86_64 brew install python@3.11; \
  fi; \
fi && \
python3.11 -m venv "$PROJECT_DIR/crm_env" && \
source "$PROJECT_DIR/crm_env/bin/activate" && \
pip install --upgrade pip setuptools wheel && \
if [[ -f "$PROJECT_DIR/requirements.txt" ]]; then \
  pip install -r "$PROJECT_DIR/requirements.txt"; \
else \
  pip install flask sqlalchemy requests; \
fi && \
echo "✅ Python 3.11 virtual environment ready at $PROJECT_DIR/crm_env!"
