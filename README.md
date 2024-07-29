# Voice-Maid

智能家庭助理，由 Azure OpenAI 驱动。

## 运行前配置

通过环境变量提供密钥和终结点，不要写入代码：

```sh
export AZURE_OPENAI_API_KEY="你的 Azure OpenAI 密钥"
export AZURE_OPENAI_ENDPOINT="https://你的资源名.openai.azure.com/"
export AZURE_OPENAI_DEPLOYMENT="Home35t16"   # 可选
export AZURE_OPENAI_API_VERSION="0613"       # 可选

python3 "import openai.py"
```
