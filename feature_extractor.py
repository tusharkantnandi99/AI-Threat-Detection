from scapy.all import *

def extract_features(packet):
    try:
        return [
            len(packet),
            packet.proto if hasattr(packet, 'proto') else 0,
            packet.sport if hasattr(packet, 'sport') else 0,
            packet.dport if hasattr(packet, 'dport') else 0
        ]
    except:
        return None
