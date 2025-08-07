# 🚀 Guia Manual para Deploy no Heroku

## Problema Identificado
O repositório Git está com lock ativo. Isso pode impedir commits e push.

## Solução: Deploy Manual no Heroku

### Passo 1: Baixar o Projeto
Primeiro, baixe todos os arquivos do projeto para sua máquina local:

```bash
# Baixe os arquivos principais:
# - app.py
# - main.py
# - models.py
# - routes.py
# - payment_api.py
# - templates/ (pasta completa)
# - Procfile
# - requirements.txt
# - runtime.txt
# - app.json
# - heroku-deploy.sh
```

### Passo 2: Criar Novo Repositório Local
```bash
# Em sua máquina local
mkdir gru-sistema-pagamento
cd gru-sistema-pagamento

# Inicializar Git
git init

# Copiar todos os arquivos baixados para esta pasta
```

### Passo 3: Configurar Heroku
```bash
# Instalar Heroku CLI (se ainda não tiver)
# Windows: https://devcenter.heroku.com/articles/heroku-cli
# macOS: brew tap heroku/brew && brew install heroku
# Ubuntu: curl https://cli-assets.heroku.com/install.sh | sh

# Login no Heroku
heroku login

# Criar aplicação (escolha um nome único)
heroku create seu-app-gru-2025
```

### Passo 4: Configurar Variáveis de Ambiente
```bash
# Gerar chave secreta
heroku config:set SESSION_SECRET=$(python3 -c 'import secrets; print(secrets.token_hex(32))')

# Configurar token Iron Pay (SUBSTITUA pelo seu token real)
heroku config:set IRONPAY_API_TOKEN=xYipgGdsLKk2779ZQHqpfm0TfZqJqJP8q5iRj272pogLoOhV5dJjY7jpftrD

# Adicionar PostgreSQL
heroku addons:create heroku-postgresql:essential-0
```

### Passo 5: Deploy
```bash
# Adicionar remote do Heroku
heroku git:remote -a seu-app-gru-2025

# Fazer commit inicial
git add .
git commit -m "Deploy inicial do sistema de pagamento PIX"

# Push para Heroku
git push heroku main
```

### Passo 6: Configurar Banco de Dados
```bash
# Criar tabelas
heroku run python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

### Passo 7: Testar
```bash
# Abrir aplicação
heroku open

# Verificar logs
heroku logs --tail

# Testar página de pagamento
curl https://seu-app-gru-2025.herokuapp.com/pagamento
```

## Alternativa: Deploy via GitHub

### Se preferir usar GitHub:

1. **Criar repositório no GitHub**
2. **Upload dos arquivos via interface web**
3. **Conectar Heroku ao GitHub:**
   - Dashboard Heroku → sua app → Deploy
   - Connect to GitHub
   - Escolher repositório
   - Enable Automatic Deploys

## Arquivos Essenciais para Deploy

Certifique-se de que estes arquivos estão na raiz do projeto:

### ✅ Procfile
```
web: gunicorn main:app --bind 0.0.0.0:$PORT
```

### ✅ requirements.txt
```
Flask==3.1.1
Flask-SQLAlchemy==3.1.1
Flask-Login==0.6.3
Werkzeug==3.1.3
gunicorn==23.0.0
psycopg2-binary==2.9.10
requests==2.32.4
email-validator==2.2.0
qrcode==8.2
Pillow==11.3.0
SQLAlchemy==2.0.41
```

### ✅ runtime.txt
```
python-3.11.9
```

### ✅ app.json (opcional)
```json
{
  "name": "GRU Sistema Pagamento",
  "description": "Sistema de pagamento PIX com Iron Pay",
  "env": {
    "SESSION_SECRET": {"generator": "secret"},
    "IRONPAY_API_TOKEN": {"required": true}
  },
  "addons": ["heroku-postgresql:essential-0"]
}
```

## Configuração Específica Iron Pay

O sistema já está configurado com:
- **Product Hash**: x6tm5numsa
- **Offer Hash**: fmxacoizx9
- **API URL**: https://api.ironpayapp.com.br
- **Valor**: R$ 78,33

## Verificação Final

Após deploy, teste:

```bash
# URL principal
curl https://seu-app.herokuapp.com/

# Página de pagamento
curl https://seu-app.herokuapp.com/pagamento

# API PIX (teste)
curl -X POST https://seu-app.herokuapp.com/api/create-pix-payment \
  -H "Content-Type: application/json" \
  -d '{"name":"Teste","email":"teste@email.com","cpf":"12345678901","phone":"11999999999"}'
```

## Troubleshooting

### Erro de Build
```bash
heroku logs --tail
# Verificar requirements.txt e Procfile
```

### Erro de Banco
```bash
# Recriar tabelas
heroku run python -c "from app import app, db; app.app_context().push(); db.drop_all(); db.create_all()"
```

### Erro de Payment
```bash
# Verificar token
heroku config:get IRONPAY_API_TOKEN
```

## Status Atual do Sistema

✅ **Iron Pay integrado** - Funcionando com hash de transação  
✅ **Layout mobile responsivo** - Interface moderna  
✅ **PostgreSQL configurado** - Compatível com Heroku  
✅ **Logs detalhados** - Para monitoramento  
✅ **Variáveis de ambiente** - Segurança configurada  

O sistema está **100% pronto para produção** no Heroku!