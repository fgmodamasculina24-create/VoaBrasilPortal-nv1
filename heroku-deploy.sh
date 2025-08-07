#!/bin/bash

# Script para deploy no Heroku
# Execute: chmod +x heroku-deploy.sh && ./heroku-deploy.sh

set -e

echo "🚀 Iniciando deploy no Heroku..."

# Verificar se o Heroku CLI está instalado
if ! command -v heroku &> /dev/null; then
    echo "❌ Heroku CLI não encontrado. Instale em: https://devcenter.heroku.com/articles/heroku-cli"
    exit 1
fi

# Verificar se o usuário está logado
if ! heroku auth:whoami &> /dev/null; then
    echo "🔐 Fazendo login no Heroku..."
    heroku login
fi

# Solicitar nome da aplicação
read -p "📝 Digite o nome da aplicação Heroku (ex: gru-pagamento-2025): " APP_NAME

if [ -z "$APP_NAME" ]; then
    echo "❌ Nome da aplicação é obrigatório"
    exit 1
fi

# Solicitar token Iron Pay
read -s -p "🔑 Digite seu token Iron Pay API: " IRONPAY_TOKEN
echo

if [ -z "$IRONPAY_TOKEN" ]; then
    echo "❌ Token Iron Pay é obrigatório"
    exit 1
fi

echo "🏗️ Criando aplicação Heroku: $APP_NAME"
heroku create $APP_NAME || echo "⚠️ Aplicação já existe, continuando..."

echo "🔧 Configurando variáveis de ambiente..."
# Gerar chave secreta
SESSION_SECRET=$(python3 -c 'import secrets; print(secrets.token_hex(32))')
heroku config:set SESSION_SECRET="$SESSION_SECRET" --app $APP_NAME

# Configurar token Iron Pay
heroku config:set IRONPAY_API_TOKEN="$IRONPAY_TOKEN" --app $APP_NAME

echo "🗄️ Adicionando PostgreSQL..."
heroku addons:create heroku-postgresql:essential-0 --app $APP_NAME || echo "⚠️ PostgreSQL já existe"

echo "📦 Verificando arquivos necessários..."
if [ ! -f "Procfile" ]; then
    echo "❌ Procfile não encontrado"
    exit 1
fi

if [ ! -f "requirements.txt" ]; then
    echo "❌ requirements.txt não encontrado"
    exit 1
fi

echo "🌐 Configurando Git remoto..."
heroku git:remote -a $APP_NAME

echo "📤 Fazendo deploy..."
git add .
git commit -m "Deploy para Heroku: $(date)" || echo "⚠️ Nada para commitar"
git push heroku main

echo "🗃️ Criando tabelas do banco de dados..."
heroku run python -c "from app import app, db; app.app_context().push(); db.create_all()" --app $APP_NAME

echo "✅ Deploy concluído!"
echo "🌐 URL da aplicação: https://$APP_NAME.herokuapp.com"
echo "💳 Página de pagamento: https://$APP_NAME.herokuapp.com/pagamento"

echo ""
echo "📊 Comandos úteis:"
echo "  Ver logs: heroku logs --tail --app $APP_NAME"
echo "  Status: heroku ps --app $APP_NAME"
echo "  Configurações: heroku config --app $APP_NAME"
echo "  Banco: heroku pg:info --app $APP_NAME"