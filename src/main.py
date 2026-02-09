import json
import logging
import threading
from src.service_manager import HoneyService, SSHPlugin # Import other plugins as needed
from api.intel_api import app as intel_api_app
import uvicorn

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger("HoneyGuard")

def load_config(config_path):
    """Loads the HoneyGuard configuration from a JSON file."""
    try:
        with open(config_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        logger.error(f"Configuration file not found at {config_path}.")
        return None
    except json.JSONDecodeError:
        logger.error(f"Invalid JSON in configuration file {config_path}.")
        return None

def start_honeypot_services(config):
    """Starts all configured honeypot services."""
    services = []
    for service_conf in config.get("services", []):
        if service_conf.get("enabled", False):
            plugin_name = service_conf.get("plugin")
            port = service_conf.get("port")
            name = service_conf.get("name")

            plugin_instance = None
            if plugin_name == "ssh_emulator":
                plugin_instance = SSHPlugin()
            # Add more plugin types here as they are developed
            # elif plugin_name == "redis_emulator":
            #     plugin_instance = RedisPlugin()

            if plugin_instance and port and name:
                honey_service = HoneyService(name, port, plugin_instance)
                honey_service.start()
                services.append(honey_service)
            else:
                logger.warning(f"Skipping misconfigured service: {name}")
    return services

def start_api_server():
    """Starts the HoneyGuard Intel API server."""
    logger.info("Starting HoneyGuard Intel API server.")
    uvicorn.run(intel_api_app, host="0.0.0.0", port=9000)

if __name__ == "__main__":
    config_path = "config/services.json"
    config = load_config(config_path)

    if config:
        # Start honeypot services in a separate thread or process if they block
        # For this skeleton, we'll assume they run in threads managed by HoneyService
        honeypot_services = start_honeypot_services(config)

        # Start the API server in a separate thread to not block the main thread
        api_thread = threading.Thread(target=start_api_server)
        api_thread.daemon = True
        api_thread.start()

        logger.info("HoneyGuard system fully initialized by MOATAZQ24. Press Ctrl+C to exit.")
        # Keep the main thread alive to allow background threads to run
        try:
            while True:
                threading.Event().wait(3600) # Wait for an hour, or until interrupted
        except KeyboardInterrupt:
            logger.info("HoneyGuard: Shutting down services.")
            for service in honeypot_services:
                service.running = False # Signal services to stop
            logger.info("HoneyGuard: Services stopped.")
    else:
        logger.error("HoneyGuard: Failed to load configuration. Exiting.")
