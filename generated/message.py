import struct


class Telemetry:
    def __init__(self, device_id, name, temperature, active):
        
        self.device_id = device_id
        
        self.name = name
        
        self.temperature = temperature
        
        self.active = active
        

    def serialize(self) -> bytes:
        payload = bytearray()
        
        
        payload.extend(struct.pack("!i", self.device_id))
        
        
        
        encoded = self.name.encode("utf-8")
        payload.extend(struct.pack("!H", len(encoded)))
        payload.extend(encoded)
        
        
        
        payload.extend(struct.pack("!d", self.temperature))
        
        
        
        payload.extend(struct.pack("?", self.active))
        
        
        return bytes(payload)

    @classmethod
    def deserialize(cls, data: bytes):
        offset = 0
        
        
        device_id, = struct.unpack_from("!i", data, offset)
        offset += 4
        
        
        
        length, = struct.unpack_from("!H", data, offset)
        offset += 2
        name = data[offset:offset + length].decode("utf-8")
        offset += length
        
        
        
        temperature, = struct.unpack_from("!d", data, offset)
        offset += 8
        
        
        
        active, = struct.unpack_from("?", data, offset)
        offset += 1
        
        
        return cls(device_id, name, temperature, active)

