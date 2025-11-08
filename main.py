from flask import Flask, render_template, request
import pandas as pd
import pickle

import numpy as np


app = Flask(__name__)



# Load your trained model
model = pickle.load(open('GBModel.pkl', 'rb'))



@app.route('/')
def home():
    
     return render_template('index.html')
    
    


       
@app.route('/predict', methods=['POST'])
def predict():
    try:
       NetThrust = float(request.form.get('NetThrust'))
       CoreNozzle = float(request.form.get('CoreNozzle'))
       BypassNozzle = float(request.form.get('BypassNozzle'))
       FuelConsumption = float(request.form.get('FuelConsumption'))
       SpecificThrust= float(request.form.get('SpecificThrust'))
       CoreNozzleVel = float(request.form.get('CoreNozzleVel'))
       CoreNozzlePressureRatio =float(request.form.get('CoreNozzlePressureRatio'))
       BypassNozzleVel = float(request.form.get('BypassNozzleVel'))
       BypassNozzlePressureRatio = float(request.form.get('BypassNozzlePressureRatio'))
       BurnerEfficiency = float(request.form.get('BurnerEfficiency'))
       EnginePressureRatio = float(request.form.get('EnginePressureRatio'))
       HPSpoolSpeed = float(request.form.get('HPSpoolSpeed'))
       LPSpoolSpeed= float(request.form.get('LPSpoolSpeed'))
       FuelFlow = float(request.form.get('FuelFlow'))
       LPTExitPressure =float(request.form.get('LPTExitPressure'))
       LPTExitTemperature= float(request.form.get('LPTExitTemperature'))
       
       
       
       
       
       

       

       

       features = pd.DataFrame([[NetThrust,
            CoreNozzle, BypassNozzle, FuelConsumption,SpecificThrust,CoreNozzleVel,CoreNozzlePressureRatio,
              BypassNozzleVel,BypassNozzlePressureRatio,BurnerEfficiency,EnginePressureRatio,HPSpoolSpeed,LPSpoolSpeed,FuelFlow,LPTExitPressure,LPTExitTemperature
            ]], columns=['NetThrust_kN','CoreNozzleGrossThrust_kN',
            'BypassNozzleGrossThrust_kN','Sp.FuelConsumption_g/(kN*s)', 'SpecificThrust_m/s', 'CoreNozzleVel.V8_m/s', 'CoreNozzlePressureRatio',
             'BypassNozzleVel.V18_m/s','BypassNozzlePressureRatio','BurnerEfficiency','EnginePressureRatioP5/P2','HPSpoolSpeed_RPM',
             'LPSpoolSpeed_RPM','FuelFlow_kg/s','LPTExitPressureP5_kPA',
             'LPTExitTemperatureT5_K'
             ])  

       
   

           

      

        # ✅ Do NOT encode manually
       
        # ✅ Let model pipeline handle encoding
       prediction = model.predict(features)[0]

       return f" TurboFan_HPC_Efficiency  : {round(prediction, 5)}"

    except Exception as e:
        raise e

       
       

















       


if __name__ == '__main__':
    app.run(debug=True)
