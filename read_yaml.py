import yaml
import paramiko

class YamlReader:
    user_name = None
    user_passwd = None
    remote_client = 'localhost'
    ssh_client = None
    file_path = None
    data = None
            
    def __init__(self, file_path, user_name=None, user_passwd=None, remote_client='localhost'):
        """ User acount is on a remote machine """
        self.file_path = file_path
        self.user_name = user_name
        self.user_passwd = user_passwd
        self.remote_client = remote_client
        if user_name is not None:
            try:
              self.ssh_client = paramiko.SSHClient()
              self.ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
              self.ssh_client.connect(hostname=remote_client,username=user_name,password=user_passwd)
            except:
                print("Error in ssh parameters")

    def open(self):
        file_handle = None
        try:
            if self.ssh_client is None:
               file_handle = open(self.file_path, 'r')
            else:
               sftp = self.ssh_client.open_sftp()
               file_handle = sftp.open(self.file_path, 'r')
            
            return file_handle
        
        except Exception as err:
            print(f"File open errored as follows: {err}")
            raise RuntimeError("Failed to open yml file")  from err
            
    def load(self):
        try:
            with self.open() as file:
                # safe_load is recommended to prevent arbitrary code execution
                self.data = yaml.safe_load(file)
                
                print("Load")
                print(self.data)
        except Exception as err:
            print(f"File load errored as follows: {err}")
            raise RuntimeError("Failed to load yml file")  from err

    def get_value(self, key, default=None):
        """Retrieves a specific value by key with an optional default."""
        try:
            if self.data is None:
               self.load()
               print("get_value")
               print(self.data)
               x = self.data.get(12345)
               print(x)
               """return self.data.get(key, default) if self.data else default"""
            return self.data.get(key)
        except Exception as err:
            print(f"Get value errored as follows: {err}")
            raise RuntimeError("Failed to get value from yml file")  from err           

if __name__ == "__main__":
    """reader = YamlReader('./secrets.yml')"""
    """db_host = reader.get_value(12345)"""
    
    reader = YamlReader(file_path='/home/nancyb/beige_secrets.yml', user_name='nancyb', user_passwd='ScrapMelee_4IxDkK', remote_client='192.168.68.119')
    db_host = reader.get_value(54321)
    car = {"12345": "balls", "67890": "sack"}
    x = car.get("12346")
    print(x)
    print(db_host)