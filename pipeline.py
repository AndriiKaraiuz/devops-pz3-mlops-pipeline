from kfp import dsl, compiler


@dsl.component(base_image="python:3.11")
def load_data() -> str:
    data = "1,2,3,4,5"
    print("Data loaded:", data)
    return data


@dsl.component(base_image="python:3.11")
def train_model(data: str) -> str:
    numbers = [int(x) for x in data.split(",")]
    model_value = sum(numbers) / len(numbers)
    print("Model trained. Average value:", model_value)
    return str(model_value)


@dsl.component(base_image="python:3.11")
def make_prediction(model_value: str) -> str:
    value = float(model_value)
    prediction = "high" if value >= 3 else "low"
    print("Prediction result:", prediction)
    return prediction


@dsl.pipeline(
    name="Simple MLOps Prediction Pipeline",
    description="Simple Kubeflow pipeline for loading data, training a model and making prediction"
)
def mlops_pipeline():
    data_task = load_data()
    train_task = train_model(data=data_task.output)
    make_prediction(model_value=train_task.output)


if __name__ == "__main__":
    compiler.Compiler().compile(
        pipeline_func=mlops_pipeline,
        package_path="mlops_pipeline.yaml"
    )