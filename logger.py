"""At here we will create logger to make logging on our code"""

import logging as lg
import os

log_dir = "logs"
log_file = "LogHistory.log"

# os.makedirs(log_dir,exist_ok=True)

log_path = os.path.join(log_dir,log_file)
  

#lg.basicConfig(filename=log_path,filemode="a",format="(%(asctime)s) => | %(name)s | => %(level)s => %(message)s")

#logger = lg.getLogger("FirstLogger")
#logger.info("ML model Run successfully")






