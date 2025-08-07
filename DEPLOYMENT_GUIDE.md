# 🚀 Guia Completo de Deploy no Heroku

## Pré-requisitos

1. **Conta Heroku**: Crie em [heroku.com](https://signup.heroku.com/)
2. **Heroku CLI**: Instale em [devcenter.heroku.com/articles/heroku-cli](https://devcenter.heroku.com/articles/heroku-cli)
3. **Git**: Já configurado no sistema
4. **Token Iron Pay**: Tenha seu token de API em mãos

## Método 1: Deploy Automático (Recomendado)

Execute o script automatizado:

```bash
./heroku-deploy.sh
```

O script irá:
- ✅ Verificar pré-requisitos
- ✅ Criar a aplicação Heroku
- ✅ Configurar variáveis de ambiente
- ✅ Adicionar PostgreSQL
- ✅ Fazer deploy completo
- ✅ Configurar banco de dados

## Método 2: Deploy Manual

### Passo 1: Login no Heroku
```bash
heroku login
```

### Passo 2: Criar aplicação
```bash
heroku create seu-app-gru-pagamento
```

### Passo 3: Configurar variáveis
```bash
# Gerar chave secreta
heroku config:set SESSION_SECRET=$(python3 -c 'import secrets; print(secrets.token_hex(32))')

# Configurar Iron Pay (substitua pelo seu token)
heroku config:set IRONPAY_API_TOKEN=seu_token_aqui
```

### Passo 4: Adicionar PostgreSQL
```bash
heroku addons:create heroku-postgresql:essential-0
```

### Passo 5: Deploy
```bash
git add .
git commit -m "Deploy inicial"
heroku git:remote -a seu-app-gru-pagamento
git push heroku main
```

### Passo 6: Configurar banco
```bash
heroku run python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

## Arquivos de Configuração Criados

### ✅ Procfile
Define como o Heroku executa a aplicação:
```
web: gunicorn main:app --bind 0.0.0.0:$PORT
```

### ✅ runtime.txt
Especifica a versão do Python:
```
python-3.11.9
```

### ✅ requirements.txt
Lista todas as dependências:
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

### ✅ app.json
Configuração completa para Heroku:
- Addons PostgreSQL
- Variáveis de ambiente
- Configurações de deploy

### ✅ .gitignore
Exclui arquivos desnecessários do Git

## Configurações do Sistema

### Variáveis de Ambiente Obrigatórias

| Variável | Descrição | Exemplo |
|----------|-----------|---------|
| `SESSION_SECRET` | Chave para sessões Flask | `abc123...` (32 chars) |
| `IRONPAY_API_TOKEN` | Token API Iron Pay | `xYipgGds...` |
| `DATABASE_URL` | PostgreSQL URL | Automático no Heroku |

### Configurações Iron Pay

O sistema está pré-configurado com:
- **Product Hash**: `x6tm5numsa`
- **Offer Hash**: `fmxacoizx9`
- **Valor fixo**: R$ 78,33

## Verificação Pós-Deploy

### 1. Testar aplicação
```bash
curl https://seu-app.herokuapp.com/
```

### 2. Verificar logs
```bash
heroku logs --tail
```

### 3. Testar pagamento PIX
```bash
curl -X POST https://seu-app.herokuapp.com/api/create-pix-payment \
  -H "Content-Type: application/json" \
  -d '{"name":"João Silva","email":"joao@teste.com","cpf":"12345678901","phone":"11999999999"}'
```

### 4. Verificar banco
```bash
heroku pg:info
heroku run python -c "from app import app, db; from models import *; app.app_context().push(); print('Tabelas:', db.metadata.tables.keys())"
```

## Comandos Úteis

### Monitoramento
```bash
# Ver logs em tempo real
heroku logs --tail

# Status da aplicação
heroku ps

# Configurações
heroku config

# Info do banco
heroku pg:info
```

### Manutenção
```bash
# Reiniciar aplicação
heroku restart

# Escalar dynos
heroku ps:scale web=1

# Conectar ao banco
heroku pg:psql
```

### Debug
```bash
# Console Python no Heroku
heroku run python

# Executar comandos
heroku run python -c "print('Hello Heroku')"
```

## Solução de Problemas

### Erro de Build
- Verifique se `requirements.txt` está correto
- Confirme que `Procfile` existe
- Veja logs: `heroku logs --tail`

### Erro de Banco
- Verifique se PostgreSQL foi adicionado: `heroku addons`
- Recrie tabelas: `heroku run python -c "from app import app, db; app.app_context().push(); db.drop_all(); db.create_all()"`

### Erro de Payment
- Verifique token Iron Pay: `heroku config:get IRONPAY_API_TOKEN`
- Teste API manualmente: ver seção "Verificação Pós-Deploy"

## URLs Finais

Após o deploy bem-sucedido:

- **Aplicação Principal**: `https://seu-app.herokuapp.com`
- **Página de Pagamento**: `https://seu-app.herokuapp.com/pagamento`
- **API PIX**: `https://seu-app.herokuapp.com/api/create-pix-payment`

## Suporte

Em caso de problemas:
1. Verifique os logs: `heroku logs --tail`
2. Confirme configurações: `heroku config`
3. Teste localmente primeiro
4. Consulte documentação Heroku: [devcenter.heroku.com](https://devcenter.heroku.com)

---

**Sistema pronto para produção no Heroku** ✅