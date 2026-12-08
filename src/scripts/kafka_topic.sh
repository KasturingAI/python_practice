kafka-topics \
  --bootstrap-server 127.0.0.1:9092 \
  --create \
  --if-not-exists \
  --topic bank.transfer \
  --partitions 3 \
  --replication-factor 1