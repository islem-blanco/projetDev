import json
from mqttasgi.consumers import MqttConsumer
from persistance.persistance_engine import persistData
class MyMqttConsumer(MqttConsumer):

    async def connect(self):
        await self.subscribe('sensor/temperature',2)
        print('MQTT connected....')
        self.room_group_name='senswor_temperature'
        #join room group
        await self.channel_layer.group_add(self.room_group_name,self.channel_name)

    async def receive(self,mqtt_message):
        print('Received a message at topic:',mqtt_message['topic'])
        print("whith payload",mqtt_message['payload'])
        print('And Qos',mqtt_message['qos'])
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                "type":"sensor.temperature",
                "message":{"payload":mqtt_message['payload'].decode("utf-8")}
            }
        )
    
    async def sensor_temperature(self,event):
        message=event["message"]

    async def disconnect(self):
        await self.unsubscribe('sensor/temperature')
    async def sensor_temperature(self,event):
        message=event["message"]
        print("bonjour " ,message)
        print(message["payload"])
        persistData(message['payload'])