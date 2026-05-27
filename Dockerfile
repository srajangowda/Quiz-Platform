# Step 1: Build React static assets
FROM node:18-slim AS builder

WORKDIR /app

# Install package manifests
COPY package.json package-lock.json* ./
RUN npm install

# Copy source code and compile Vite bundle
COPY . .
RUN npm run build

# Step 2: Serve compiled folder via high-efficiency Nginx server
FROM nginx:alpine

# Copy built bundle from previous stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy standard nginx configs to support client-side React Router redirects
RUN echo 'server { \
    listen 80; \
    location / { \
        root /usr/share/nginx/html; \
        index index.html index.htm; \
        try_files $uri $uri/ /index.html; \
    } \
}' > /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
