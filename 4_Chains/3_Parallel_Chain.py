from llm_manager import get_llm_instance
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.base import RunnableParallel

# 1. Prompt Engineering
prompt1 = PromptTemplate(
    template="Write 5 quiz and answer from the following text \n {text}",
    input_variables=['text']
)
prompt2 = PromptTemplate(
    template="Write a short and simple note from the following text \n {text}",
    input_variables=['text']
)
prompt3 = PromptTemplate(
    template="Merge the following provided quiz and notes into a sigle document \n notes are {notes} and quiz are {quiz}",
    input_variables=['notes','quiz']
)

# 2. Model Build
llm = get_llm_instance()

# 3. Output Parser
output_parser = StrOutputParser()

# 4. Build Chain

parallel_chain = RunnableParallel({
    'quiz':  prompt1 | llm | output_parser,
    'notes':  prompt2 | llm | output_parser
})

chain =  parallel_chain | prompt3 | llm | output_parser


# 5. Inference

text = """
Support vector machines (SVMs) are a set of supervised learning methods used for classification, regression and outliers detection.

The advantages of support vector machines are:

Effective in high dimensional spaces.

Still effective in cases where number of dimensions is greater than the number of samples.

Uses a subset of training points in the decision function (called support vectors), so it is also memory efficient.

Versatile: different Kernel functions can be specified for the decision function. Common kernels are provided, but it is also possible to specify custom kernels.

The disadvantages of support vector machines include:

If the number of features is much greater than the number of samples, avoid over-fitting in choosing Kernel functions and regularization term is crucial.

SVMs do not directly provide probability estimates, these are calculated using an expensive five-fold cross-validation (see Scores and probabilities, below).

The support vector machines in scikit-learn support both dense (numpy.ndarray and convertible to that by numpy.asarray) and sparse (any scipy.sparse) sample vectors as input. However, to use an SVM to make predictions for sparse data, it must have been fit on such data. For optimal performance, use C-ordered numpy.ndarray (dense) or scipy.sparse.csr_matrix (sparse) with dtype=float64.
"""

response = chain.invoke({'text':text})

print(response)

chain.get_graph().print_ascii()