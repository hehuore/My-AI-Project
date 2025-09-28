# logger.py
# 日志输出模块
import logging
import os
from datetime import datetime

class Logger:
    def __init__(self, log_dir: str = "logs", log_file: str = None):
        """
        日志模块
        :param log_dir: 日志文件存放目录
        :param log_file: 日志文件名（默认使用日期命名）
        """
        os.makedirs(log_dir, exist_ok=True)
        if not log_file:
            log_file = datetime.now().strftime("%Y-%m-%d") + ".log"
        log_path = os.path.join(log_dir, log_file)

        # 配置 logging
        self.logger = logging.getLogger("AgentLogger")
        self.logger.setLevel(logging.DEBUG)

        # 避免重复 handler
        if not self.logger.handlers:
            # 文件输出
            fh = logging.FileHandler(log_path, encoding="utf-8")
            fh.setLevel(logging.DEBUG)

            # 控制台输出
            ch = logging.StreamHandler()
            ch.setLevel(logging.INFO)

            # 格式
            formatter = logging.Formatter(
                "[%(asctime)s] [%(levelname)s] %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S"
            )
            fh.setFormatter(formatter)
            ch.setFormatter(formatter)

            self.logger.addHandler(fh)
            self.logger.addHandler(ch)

    def info(self, msg: str):
        self.logger.info(msg)

    def warning(self, msg: str):
        self.logger.warning(msg)

    def error(self, msg: str):
        self.logger.error(msg)

    def debug(self, msg: str):
        self.logger.debug(msg)
