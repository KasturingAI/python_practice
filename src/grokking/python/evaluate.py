from redis import Redis

client = Redis(host='127.0.0.1',port=6379,db=0, decode_responses=True)
client.config_set('maxmemory-policy','allkeys-lru')
print(client.config_get('maxmemory-policy'))
client.config_set('maxmemory-policy','allkeys-lfu')
print(client.config_get('maxmemory-policy'))
client.config_set('maxmemory-policy','allkeys-random')
print(client.config_get('maxmemory-policy'))