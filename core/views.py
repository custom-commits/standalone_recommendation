from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt

#Recommendation libraries
import pandas as pd 
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
import numpy as np

# Convert json to Dataframes
import json

#import sql 
import mysql.connector

mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="AppOctet@recom123",
  database="recommendation_system"
)


mycursor = mydb.cursor()

# ds=pd.read_csv('core/sample_request.csv')
# print(ds)


# def item(id):  
#   return ds.loc[ds['id'] == id]['description'].tolist()[0].split(' - ')[0] 
# Just reads the results out of the dictionary.def recommend(item_id, num):
def recommend(product_set_json,item_id, num=4):
        # print("Recommending " + str(num) + " products similar to " + item(item_id) + "...")   
        print("-------")

        # print("Print CSV")  
        # ds=pd.read_csv('core/sample-data.csv')
        # print(ds)

        print("Print JSON")  
        # with open('core/sample_request.json') as fp:
        #     data = json.load(fp)

        data=product_set_json

        # df = pd.read_json('core/sample_request.json') 
        ds = pd.json_normalize(data['product_set'])
        print(ds)


        tf = TfidfVectorizer(analyzer='word', ngram_range=(1, 3), min_df=0, stop_words='english')
        tfidf_matrix = tf.fit_transform(ds['description'])


        cosine_similarities = linear_kernel(tfidf_matrix, tfidf_matrix)
        results = {}
        cosine_similarities = linear_kernel(tfidf_matrix, tfidf_matrix)
        results = {}
        for idx, row in ds.iterrows():
            similar_indices = cosine_similarities[idx].argsort()[:-100:-1] 
            similar_items = [(cosine_similarities[idx][i], ds['id'][i]) for i in similar_indices] 
            results[row['id']] = similar_items[1:]

        recs = results[item_id][:num]   
        #print(recs)
        #return(recs)
        recommended_products1=[]

        for rec in recs: 
            if(rec[0]>=0.05):
                recommended_products1.append(int(rec[1]))
                print(recommended_products1)
      #print("Recommended: " + item(rec[1]) +rec[1]+ " (score:" +      str(rec[0]) + ")" )
    #   result=dict(rec)
        return (recommended_products1)
def recommendname(product_set_json,item_id, num=4):
        # print("Recommending " + str(num) + " products similar to " + item(item_id) + "...")   
        print("-------")

        # print("Print CSV")  
        # ds=pd.read_csv('core/sample-data.csv')
        # print(ds)

        print("Print JSON")  
        # with open('core/sample_request.json') as fp:
        #     data = json.load(fp)

        data=product_set_json

        # df = pd.read_json('core/sample_request.json') 
        ds = pd.json_normalize(data['product_set'])
        print(ds)


        tf = TfidfVectorizer(analyzer='word', ngram_range=(1, 3), min_df=0, stop_words='english')
        tfidf_matrix = tf.fit_transform(ds['name'])


        cosine_similarities = linear_kernel(tfidf_matrix, tfidf_matrix)
        results = {}
        cosine_similarities = linear_kernel(tfidf_matrix, tfidf_matrix)
        results = {}
        for idx, row in ds.iterrows():
            similar_indices = cosine_similarities[idx].argsort()[:-100:-1] 
            similar_items = [(cosine_similarities[idx][i], ds['id'][i]) for i in similar_indices] 
            results[row['id']] = similar_items[1:]

        recs = results[item_id][:num]   
        #print(recs)
        #return(recs)
        recommended_products1=[]

        for rec in recs: 
            if(rec[0]>=0.05):
                recommended_products1.append(int(rec[1]))
                print(recommended_products1)
      #print("Recommended: " + item(rec[1]) +rec[1]+ " (score:" +      str(rec[0]) + ")" )
    #   result=dict(rec)
        return (recommended_products1)

def get_method(request):
    #if request.method =='GET':
        # data={
        #     'name':'rishi'
        # }
        # print(data)
        #'SELECT * FROM  recommended_product_list' 
    mycursor = mydb.cursor()

    sql = "SELECT * FROM recommended_product_list WHERE Client_ID = %s"
    adr = (request.GET["client_id"],)
        

    mycursor.execute(sql, adr)
    recommended_products=[]
        
        
    myresult = mycursor.fetchall()
    for i in myresult:
            my_array=np.array(i)
            print("list to array")
            print(i)
           # client_id=my_array[1]
            #product_id=my_array[2]
            #recommended_product=my_array[3]
           # print("single value sepration")
            single_recommendation={}
            single_recommendation['Client_id']=my_array[1]
            single_recommendation['product_id']=my_array[2]
            single_recommendation['products']=my_array[3]
            single_recommendation['productsbyname']=my_array[4]
            
            recommended_products.append(single_recommendation)
            # print(client_id)
            # print(product_id)
            # print(recommended_product)
        # client_id=my_array[1]
        # id=client_id[1]
        # print(id)
        

        #client_id = request.client_id
        # client_id=request.GET['Client_ID']
        # print("client id is :")
        # print(client_id)
        
        
            # print("Client_id: ")
            # print(client_id)
            # single_recommendation['product_id']=id
            # single_recommendation['products']=single_recommended_products
            # print("REcommended products for id :: ")
            # print(joined_string)
            

    res={
            "error":False,
            "message":"success",
            "recommended_products":recommended_products
        }
        
    return JsonResponse(res,safe=False)

@csrf_exempt
def post_method(request):
    # if request.method =='POST':
    #     data={
    #         'name':'rishi'
    #     }
        print("product_set")

        product_set = JSONParser().parse(request)
        client_id = product_set['client_id']
        mycursor = mydb.cursor()

        sql = "DELETE FROM recommended_product_list WHERE Client_ID= %s"
        adr=(client_id,)

        mycursor.execute(sql,adr)

        #mydb.commit()
        # print(product_set)
        print("this is client id :")
        print(client_id)

        # print("raw_ids")
        product_list=product_set['product_set']
        # print(raw_ids)

            
        recommended_products=[]
        
        
        for product in product_list:
            
            id=product['id']
            print("finding products for id :: "+str(id))   
            single_recommended_products = recommend(product_set,id)
            single_recommended_products_name = recommendname(product_set,id)
            single_recommendation={}
            single_recommendation['product_id']=id
            single_recommendation['products']=single_recommended_products
            print("REcommended products for id :: ")
            print(single_recommendation)    
            recommended_products.append(single_recommendation)
            #print("this is it : ")
            #print(single_recommended_products)
            #my_array= np.array(single_recommended_products)
            #print("list to array:")
            # print(my_array)
            #joined_string = ",".join(single_recommended_products)
            converted_list = [str(element) for element in single_recommended_products]
            joined_string = ",".join(converted_list)
            converted_list_name = [str(element) for element in single_recommended_products_name]
            joined_string_name = ",".join(converted_list_name)
            print("list to comma seprated string")
            print(joined_string)
                # for i in single_recommended_products:
                #     list_of_product=i
                #     i+=1
                #     print (list_of_product)
            sql = "INSERT INTO recommended_product_list ( Client_ID,	RecommendBy_Product_id, Recommended_product_id, Recommended_product_id_by_name) VALUES (%s,%s,%s,%s)"
            val = (client_id,id,joined_string,joined_string_name)
            mycursor.execute(sql, val)
            mydb.commit()
            print(mycursor.rowcount, "record inserted.")


            
            
          
                


    
        # ds=pd.read_csv('core/sample-data.csv')
        # print(ds)
        # recommended_ids=recommend(product_set,item_id=25)
        # print("REcommeded ids ")
        # print(recommended_ids)
        #numpyArray=json.dumps({"data":id})
        # print(id,type)
        #return JsonResponse(numpyArray,safe=False)

        res={
            "error":False,
            "message":"success",
            "recommended_products":recommended_products
        }
        


        
       # list_of_integers = [int(i) for i in single_recommendation]

        
       

        # mydb.commit()

        # print(mycursor.rowcount, "record inserted.")



        return JsonResponse(res,safe=False)
