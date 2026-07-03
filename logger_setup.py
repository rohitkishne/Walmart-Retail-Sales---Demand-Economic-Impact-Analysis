# Import Logger
import logging

# Configure Logging
logging.basicConfig(
    filename='Walmart_Analysis.log',
    level=logging.INFO,
    format='%(asctime)s-%(levelname)s-%(message)s',
    filemode='w'
)
