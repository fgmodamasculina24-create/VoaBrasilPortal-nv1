# Guia de Recolhimento da União - Sistema de Pagamento

Sistema brasileiro de pagamento para Agentes de Apoio ao Conselho Tutelar com integração Iron Pay PIX.

## Características

✅ **Gateway Iron Pay**: Integração completa com processamento PIX
✅ **Design Responsivo**: Interface mobile-first otimizada
✅ **Segurança**: Criptografia de ponta a ponta
✅ **Governo Federal**: Padrões visuais oficiais gov.br
✅ **PostgreSQL**: Base de dados robusta

## Tecnologias

- **Backend**: Flask (Python 3.11)
- **Database**: PostgreSQL com SQLAlchemy
- **Pagamentos**: Iron Pay API
- **Frontend**: Tailwind CSS + JavaScript
- **Deployment**: Heroku Ready

## Deployment no Heroku

### Preparação

1. **Clone o repositório:**
```bash
git clone <seu-repositorio>
cd gru-sistema-pagamento
```

2. **Instale Heroku CLI:**
```bash
# macOS
brew tap heroku/brew && brew install heroku

# Ubuntu/Debian
curl https://cli-assets.heroku.com/install.sh | sh
```

3. **Login no Heroku:**
```bash
heroku login
```

### Deploy

1. **Crie a aplicação Heroku:**
```bash
heroku create seu-app-gru-pagamento
```

2. **Configure as variáveis de ambiente:**
```bash
# Gerar chave secreta
heroku config:set SESSION_SECRET=$(python -c 'import secrets; print(secrets.token_hex(32))')

# Token Iron Pay (substitua pelo seu token real)
heroku config:set IRONPAY_API_TOKEN=seu_token_iron_pay_aqui
```

3. **Deploy:**
```bash
git add .
git commit -m "Deploy inicial do sistema de pagamento"
git push heroku main
```

4. **Criar tabelas do banco:**
```bash
heroku run python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

### Configurações do Iron Pay

O sistema está configurado com:
- **Product Hash**: `x6tm5numsa`
- **Offer Hash**: `fmxacoizx9`
- **Valor fixo**: R$ 78,33

### Estrutura do Projeto

```
├── app.py              # Configuração Flask
├── main.py             # Ponto de entrada
├── models.py           # Modelos do banco
├── routes.py           # Rotas da aplicação
├── payment_api.py      # Integração Iron Pay
├── templates/          # Templates HTML
├── static/             # Arquivos estáticos
├── Procfile           # Configuração Heroku
├── requirements.txt   # Dependências Python
└── runtime.txt        # Versão Python
```

### Variáveis de Ambiente

| Variável | Descrição | Obrigatória |
|----------|-----------|-------------|
| `SESSION_SECRET` | Chave para sessões Flask | ✅ |
| `IRONPAY_API_TOKEN` | Token API Iron Pay | ✅ |
| `DATABASE_URL` | PostgreSQL URL | ✅ (auto) |

### Monitoramento

Após o deploy, monitore:

```bash
# Ver logs em tempo real
heroku logs --tail

# Status da aplicação
heroku ps

# Configurações
heroku config
```

### URLs importantes

- **Aplicação**: `https://seu-app-gru-pagamento.herokuapp.com`
- **Página de Pagamento**: `/pagamento`
- **API PIX**: `/api/create-pix-payment`

## Suporte

Para questões técnicas, verifique:
1. Logs do Heroku: `heroku logs --tail`
2. Status Iron Pay API: Console do desenvolvedor
3. Configurações de ambiente: `heroku config`

---

**Governo Federal do Brasil** | **Iron Pay Integration** | **Sistema Seguro de Pagamentos**