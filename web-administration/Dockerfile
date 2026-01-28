FROM node:16 as build
ARG BACKEND_URL

# make the 'src' folder the current working directory
WORKDIR /src

# copy both 'package.json' and 'package-lock.json' (if available)
COPY package*.json ./

# install project dependencies
RUN npm ci

# copy project files and folders to the current working directory (i.e. 'src' folder)
COPY . .

# build app
RUN VITE_BACKEND_ADDRESS=${BACKEND_URL} npm run build

############################

FROM nginx:stable-alpine

# make the 'app' folder the current working directory
WORKDIR /app

# Copy nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf

# Copy built app
COPY --from=build /src/dist .

EXPOSE 8081
ENTRYPOINT ["nginx", "-g", "daemon off;"]
