# README #
### How to run Fast API server ###

## Requirements ##
- Python 3.x
- FastAPI
- uvicorn

## Installation ##
1. Clone this repository:
```sh
git clone https://git.pef.mendelu.cz/spatialhub/harverstor/backend.git
```

2. Create a virtual environment:
```sh
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```sh
pip install -r requirements.txt
```

3. Set the environment variables (create or copy file .env in the root of the project) with the following content:
```
SERVER_URL=https://auth.debug.mm.spatialhub.cz/auth/
CLIENT_ID=web
REALM_NAME=harvestor
```

2. Start the server:

```sh
uvicorn app:app --host 0.0.0.0 --port 3000 --reload
```

## Security Considerations ##

- Ensure that your API key is kept private and not shared with unauthorized users.

## Performance Considerations ##

- Consider using a load balancer or scaling up the number of worker processes to handle high traffic loads.


## Build in Docker

```sh
docker build -t harvestor-backend .
docker run -p 3000:3000 harvestor-backend
```