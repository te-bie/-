import pytest
import yaml
def add(a, b):
    return a + b
files=open("datayaml.yaml","r",encoding="utf-8")
datax=yaml.load(files,Loader=yaml.FullLoader)
class TestAdd:
    @pytest.mark.parametrize("datas",datax)
    def test_add(self,datas):
        assert add(datas["a"],datas["b"]) == datas["c"]

