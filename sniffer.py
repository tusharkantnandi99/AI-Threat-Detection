from scapy.all import sniff
import requests
import sys
import os

sys.path.append(os.path.abspath("../utils"))
from feature_extractor import extract_features

def process_packet(packet):
    features = extract_features(packet)

    if features:
        try:
            requests.post(
                "http://127.0.0.1:5000/predict",
                json={"data": features}
            )
        except:
            pass

if __name__ == "__main__":
    sniff(prn=process_packet, store=False)
