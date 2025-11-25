1. **Model**
   1. Chat Model (Local HuggingFace )  [==>](1_Model/1_Chat_Model_HuggingFace/1_Chat_Model_HuggingFace.py) 
   2. Embedded Model  (Local HuggingFace)   [==>](1_Model/2_Embedding_Model_HuggingFace/1_Embedding_Model_HuggingFace.py) 
2. **Prompt**
   1. Single Message
      1. Using prompt generator  
         - Prompt Generator [==>](2_Prompt_Engineering/1_Single_Message/1_Using_Propmpt_Generator/1_Propmpt_Generator.py)  
         - Using Prompt [==>](2_Prompt_Engineering/1_Single_Message/1_Using_Propmpt_Generator/2_Using_Prompt.py)    
           
   2. List of Message
      1. Static Chatbot   [==>](2_Prompt_Engineering/2_List_of_Messages/1_Static_Message/1_Static_Chatbot.py) 
      2. Dynamic Chatbot   
         1. Without Database [==>](2_Prompt_Engineering/2_List_of_Messages/2_Dynamic_Message/1_Without_Database/1_Dynamic_Message.py)     
         2. Using Database [==>](2_Prompt_Engineering/2_List_of_Messages/2_Dynamic_Message/2_Using_Database/1_Dynamic_Message_Using_Database.py)     
3. **Structural Output**
   1. Using String Output Parser   [==>](3_Structural_Output/1_String_Output_Parser.py)     
   2. Using Prompt Engineering [==>](3_Structural_Output/2_Using_Prompt_Engineering.py)     
         
4. **Chains**
   1. Simple Chain   [==>](4_Chains/1_Single_Chain.py)     
   2. Sequential Chain   [==>](4_Chains/2_Sequencial_Chain.py)     
   3. Parallel Chain   [==>](4_Chains/3_Parallel_Chain.py)     
   4. Conditional Chain   [==>](4_Chains/4_Conditional_Chain.py)     
5. **Runnable**
   1. Task Specific Runnable
      1. Without Runnable   [==>](5_Runnables/1_Task_Spefic_Runnable/1_WIthout_Runnables.py)     
      2. Using Runnable   [==>](5_Runnables/1_Task_Spefic_Runnable/2_Using_Runnable.py)     
   2. Runnable Primitive
      1. Runnable Sequence   [==>](5_Runnables/2_Runnable_Primitive/1_Runnable_Sequence.py)     
      2. Runnable Parallel   [==>](5_Runnables/2_Runnable_Primitive/2_Runnable_Parallel.py)     
      3. Runnable Passthrough   [==>](5_Runnables/2_Runnable_Primitive/3_Runnable_Passthrough.py)     
      4. Runnable Lambda   [==>](5_Runnables/2_Runnable_Primitive/4_Runnable_Lambda.py)     
      5. Runnable Lambda Multi Return   [==>](5_Runnables/2_Runnable_Primitive/5_Runnable_Lambda_multireturn.py)     
      6. Runnable Branch   [==>](5_Runnables/2_Runnable_Primitive/6_Runnable_Conditional.py)     
6. **Components**
   1. Document Loader
      1. Doc File Loader   [==>](6_Components/1_Document_Loader/1_Doc_File_Loader.py)     
      2. Pdf Loader   [==>](6_Components/1_Document_Loader/2_pdf_loader.py)     
      3. Dictionary Loader   [==>](6_Components/1_Document_Loader/3_Directory_loader.py) 
      4. Web Loader   [==>](6_Components/1_Document_Loader/4_Web_Loader.py)     
      5. CSV Loader   [==>](6_Components/1_Document_Loader/5_CSV_loader.py)     
   2. Text Splitter
      1. Length Based Splitter
         1. Letter Based    [==>](6_Components/2_Text_Spilitter/1_Length_Based/1_Letter_Based_Spiltting.py)     
         2. Recursive  [==>](6_Components/2_Text_Spilitter/1_Length_Based/2_Recusive_Spllit.py)      
      2. Document Structured Based Splitter
         1. Python Code   [==>](6_Components/2_Text_Spilitter/2_Structural_Based/1_Python_Code_Documents.py)
         2. JAVA Code   [==>](6_Components/2_Text_Spilitter/2_Structural_Based/2_Java_Code_Documents.py)    
      3. Dynamic Meaning Based Splitter   [==>](6_Components/2_Text_Spilitter/3_Symantic_Meaning_Based/1_Symantic_Meaning_Based.py) 
      
7. **Vector Store**   [==>](7_Vector_Stores/1_Vector_Stores_FAISS.ipynb)    
8. **Retriever**
      1. Data Source Based
         1. Wikipedia Retriever   [==>](8_Retriver/1_Based_on_Data_Source/1_Wikipidia_Retriever.ipynb)    
         2. Vector Stored Retriever   [==>](8_Retriver/1_Based_on_Data_Source/2_Retrieve_From_Vector_Stores_FAISS.ipynb)    
      2. Search Method Based
         1. Maximum Marginal Retriever   [==>](8_Retriver/2_Search_Based_Method/1_Maximum_Marginal_Retriever.ipynb)     
9. **RAG**
   1. Youtube Chatbot   [==>](9_RAG_Applications/1_Youtube_Chatbot.ipynb)
