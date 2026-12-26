from confluent_kafka.admin import AdminClient, NewTopic

admin = AdminClient({'bootstrap.servers':'127.0.0.1:9092'})

def create_topic(topic_name):
    admin.create_topics([
        NewTopic(
            topic=topic_name,
            num_partitions=1,
            replication_factor=2
        )
    ])

    print('Topic Created')

def list_topics():
    topics = admin.list_topics().topics
    for topic in topics:
        print(topic)
#create_topic('python.client.topic')
list_topics()