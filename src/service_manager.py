"""
HoneyGuard Service Manager

This module orchestrates the deployment and management of deceptive services (honeypots).
It handles incoming connections and dispatches them to appropriate plugins for interaction.
Developed and maintained by MOATAZQ24.
"""

import socket
import threading
import logging
import json

class HoneyService:
    def __init__(self, name, port, plugin_instance):
        self.name = name
        self.port = port
        self.plugin = plugin_instance # An instance of a HoneyGuard plugin
        self.running = False
        logging.info(f"HoneyGuard: Initializing service \'{name}\' on port {port} (Dev: MOATAZQ24)")

    def start(self):
        """
        Starts the honeypot service, binding to the specified port and listening for incoming connections.
        Each new connection is handled in a separate thread.
        """
        self.running = True
        self.thread = threading.Thread(target=self.listen)
        self.thread.daemon = True # Allow main program to exit even if threads are running
        self.thread.start()
        logging.info(f"HoneyGuard: Service \'{self.name}\' started and listening on port {self.port}.")

    def listen(self):
        """
        The main listening loop for the honeypot service.
        Accepts connections and passes them to the associated plugin.
        """
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("0.0.0.0", self.port))
                s.listen()
                logging.debug(f"HoneyGuard: Service \'{self.name}\' bound to 0.0.0.0:{self.port}.")
                while self.running:
                    conn, addr = s.accept()
                    logging.warning(f"[ALERT] HoneyGuard: Connection to \'{self.name}\' from {addr[0]}:{addr[1]}")
                    # Dispatch to plugin for deceptive interaction
                    threading.Thread(target=self.plugin.handle, args=(conn, addr)).start()
            except Exception as e:
                logging.error(f"HoneyGuard: Failed to start service \'{self.name}\' on port {self.port}: {e}")

class SSHPlugin:
    """
    A sample plugin for emulating an SSH service.
    Captures basic interaction and logs attacker input.
    """
    def handle(self, conn, addr):
        """
        Handles an incoming connection for the SSH honeypot.
        
        Args:
            conn (socket.socket): The connection socket.
            addr (tuple): The address of the connecting client (IP, Port).
        """
        try:
            # Send a fake SSH Banner to the client
            conn.sendall(b"SSH-2.0-OpenSSH_8.2p1 Ubuntu-4ubuntu0.5\n")
            logging.debug(f"HoneyGuard SSH: Sent banner to {addr[0]}.")
            
            # Capture initial authentication attempts (e.g., username/password)
            data = conn.recv(1024)
            if data:
                logging.info(f"[PAYLOAD] HoneyGuard SSH: Attacker {addr[0]} sent: {data.hex()}")
                # Send a fake failure message
                conn.sendall(b"Permission denied, please try again.\n")
            
        except Exception as e:
            logging.error(f"HoneyGuard SSH Plugin Error with {addr[0]}: {e}")
        finally:
            conn.close()
            logging.debug(f"HoneyGuard SSH: Connection from {addr[0]} closed.")
