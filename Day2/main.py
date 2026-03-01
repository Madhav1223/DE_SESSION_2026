import snowflake.connector
import os
import configparser

class SnowflakeUploader:
    def __init__(self, config_file, stage, file_path):
        # Read connection details from config file
        self.config_file = config_file
        self.stage = stage
        self.file_path = file_path
        self.config = self.load_config()

        # Snowflake connection parameters
        self.user = self.config['connections.my_connection']['user']
        self.password = self.config['connections.my_connection']['password']
        self.account = self.config['connections.my_connection']['account']
        self.role = self.config['connections.my_connection']['role']
        self.warehouse = self.config['connections.my_connection']['warehouse']
        self.database = self.config['connections.my_connection']['database']
        self.schema = self.config['connections.my_connection']['schema']

        # Connect to Snowflake
        self.conn = self.create_connection()

    def load_config(self):
        """Load configuration file."""
        config = configparser.ConfigParser()
        config.read(self.config_file)
        return config

    def create_connection(self):
        """Establish the Snowflake connection."""
        try:
            connection = snowflake.connector.connect(
                user=self.user,
                password=self.password,
                account=self.account,
                role=self.role,
                warehouse=self.warehouse,
                database=self.database,
                schema=self.schema
            )
            print("Connection established successfully.")
            return connection
        except Exception as e:
            print(f"Error establishing connection: {e}")
            return None

    def upload_file_to_stage(self):
        """Upload CSV file to Snowflake stage."""
        try:
            if not os.path.exists(self.file_path):
                raise FileNotFoundError(f"The file {self.file_path} does not exist.")
            
            cursor = self.conn.cursor()
            print(f"Uploading file {self.file_path} to stage {self.stage}...")
            # Upload directly to stage root (don't include filename in stage path)
            stage_path = f"@{self.stage}"
            put_command = f"PUT file://{self.file_path} {stage_path} AUTO_COMPRESS=TRUE"
            
            cursor.execute(put_command)
            print(f"File {os.path.basename(self.file_path)} uploaded to stage {self.stage}.")

            # verify upload
            list_command = f"LIST @{self.stage}"
            cursor.execute(list_command)
            print("Files in stage:")        
            for row in cursor.fetchall():
                print(row[0])  # Print the file names in the stage
            
            cursor.close()
        except Exception as e:
            print(f"Error uploading file to stage: {e}")
    

    def close_connection(self):
        """Close the Snowflake connection."""
        try:
            self.conn.close()
            print("Connection closed successfully.")
        except Exception as e:
            print(f"Error closing connection: {e}")

# Usage Example
if __name__ == "__main__":
    # Configuration file and other parameters
    CONFIG_FILE = 'config.ini'  
    STAGE = 'my_stg'  # Snowflake stage name
    FILE_PATH = 'test.csv'  # Path to the CSV file you want to upload

    uploader = SnowflakeUploader(
        config_file=CONFIG_FILE, 
        stage=STAGE, 
        file_path=FILE_PATH
    )
    

    uploader.upload_file_to_stage()
    uploader.close_connection()

