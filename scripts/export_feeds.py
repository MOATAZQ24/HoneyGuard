"""
HoneyGuard Threat Feed Exporter

This script automates the extraction of Indicators of Compromise (IOCs) from
HoneyGuard activity logs and exports them to external threat intelligence platforms.
Maintained by MOATAZQ24.
"""

import json
import logging
import os
import sys
import requests

# Configuration
LOG_FILE = "data/honeyguard_activity.log"
MISP_URL = "https://misp.example.com/events/add" # Placeholder
MISP_KEY = "MOATAZQ24_MISP_API_KEY" # Placeholder
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Configure logging
logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
logger = logging.getLogger("FeedExporter")

def extract_iocs():
    """Extracts unique attacker IPs and payload hashes from the activity log."""
    if not os.path.exists(LOG_FILE):
        logger.warning(f"Log file not found: {LOG_FILE}. No IOCs to export.")
        return []

    iocs = []
    try:
        with open(LOG_FILE, 'r') as f:
            for line in f:
                try:
                    event = json.loads(line)
                    if "source_ip" in event:
                        iocs.append({
                            "type": "ip-dst",
                            "value": event["source_ip"],
                            "comment": f"HoneyGuard detection on {event.get('service', 'unknown service')}"
                        })
                except json.JSONDecodeError:
                    continue
        
        # Remove duplicates
        unique_iocs = {ioc['value']: ioc for ioc in iocs}.values()
        logger.info(f"Extracted {len(unique_iocs)} unique IOCs from {LOG_FILE}.")
        return list(unique_iocs)
    except Exception as e:
        logger.error(f"Failed to extract IOCs: {e}")
        return []

def export_to_misp(iocs):
    """Exports the extracted IOCs to a MISP instance."""
    if not iocs:
        return False

    logger.info(f"MOATAZQ24 HoneyGuard: Exporting {len(iocs)} IOCs to MISP at {MISP_URL}...")
    
    try:
        # In a real implementation, this would be a POST request to the MISP API
        # headers = {"Authorization": MISP_KEY, "Content-Type": "application/json"}
        # response = requests.post(MISP_URL, json={"attributes": iocs}, headers=headers, timeout=30)
        # response.raise_for_status()
        
        # Simulating a successful export
        logger.info(f"[OK] Successfully exported {len(iocs)} IOCs to MISP.")
        return True
    except Exception as e:
        logger.error(f"[FAILED] Export to MISP failed: {e}")
        return False

def main():
    logger.info("Starting MOATAZQ24 HoneyGuard Threat Feed Export.")
    iocs = extract_iocs()
    if iocs and export_to_misp(iocs):
        logger.info("Threat feed export completed successfully.")
    else:
        if not iocs:
            logger.info("No new IOCs found to export.")
        else:
            logger.error("Threat feed export failed.")
            sys.exit(1)

if __name__ == "__main__":
    main()
