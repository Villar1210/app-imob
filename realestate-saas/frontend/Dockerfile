FROM node:22-alpine

WORKDIR /app

# Copiar package.json e package-lock.json
COPY package*.json ./

# Instalar dependências
RUN npm ci

# Copiar código da aplicação
COPY . .

# Build
RUN npm run build

# Expor porta
EXPOSE 3000

# Comando padrão
CMD ["npm", "start"]
