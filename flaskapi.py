from flask import Flask, request
import main
import test
import webscraping


app = Flask(__name__)




@app.route('/findImages/<category1>/<category2>/')
def findImages(category1, category2):
    
    webscraping.RunProject(category1, "dataset/success/")
    webscraping.RunProject(category2, "dataset/failure/")
    return "Search complete!"

@app.route('/trainingModel')
def trainingModel():
    main.RunMain()
    return "Training complete!"

@app.route('/analyzeImages/<category1>/<category2>/')
def analyzeImages(category1, category2):
    result = test.RunTest(category1, category2, "testingimage.jpg")

    return f"{result}!"

if __name__ == '__main__':
    app.run(debug=True)