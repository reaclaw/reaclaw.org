npm install -g newman
curl -LO https://reaclaw.org/examples/reaclaw.postman_collection.json
newman run reaclaw.postman_collection.json --insecure --env-var key=$REACLAW_KEY
