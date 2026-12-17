from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames

# 1. Credentials
credentials = Credentials(
    url="https://us-south.ml.cloud.ibm.com"
)

# 2. Model parameters
params = {
    GenTextParamsMetaNames.DECODING_METHOD: "greedy",
    GenTextParamsMetaNames.MAX_NEW_TOKENS: 100
}

# 3. Initialize Llama model
model = ModelInference(
    model_id="meta-llama/llama-4-maverick-17b-128e-instruct-fp8",
    params=params,
    credentials=credentials,
    project_id="skills-network"
)

# 4. Prompt formatting with special tokens
text = """<|begin_of_text|><|start_header_id|>system<|end_header_id|>

You are an expert assistant who provides concise and accurate answers.<|eot_id|>

<|start_header_id|>user<|end_header_id|>

What is the capital of Canada?<|eot_id|>

<|start_header_id|>assistant<|end_header_id|>

"""

# 5. Generate response
response = model.generate(text)

# 6. Extract and display output
output = response["results"][0]["generated_text"]

print(output.strip())