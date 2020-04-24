Welcome to the covid-19-sas wiki!


# Output Files Notes
**OUTPUT:**
- `STORE.MODEL_FINAL`: The model output saves to in `STORE.MODEL_FINAL` which has descriptive labels for each column.
- `STORE.SCENARIOS`: The scenario parameters (input and calculated) are stored in `STORE.SCENARIOS` which has labels for each column and links to `STORE.MODEL_FINAL` on the columns: `ScenarioIndex`, `ScenarioUser`, `ScenarioSource`.
- `STORE.INPUTS`: The inputs to the `%EasyRun` macro are stored in `STORE.INPUTS` for easy review and inclusion in reporting by linking to `STORE.MODEL_FINAL` on the columns: `ScenarioIndex`, `ScenarioUser`, `ScenarioSource`.
- `STORE.FIT_INPUT`: The ModelType="TMODEL - SEIR - FIT" stores input data in `STORE.FIT_INPUT`.
- `STORE.FIT_PRED`: The ModelType="TMODEL - SEIR - FIT" stores prediction from the fit in `STORE.FIT_PRED` Links to other files on the columns `ModelType` and the columns: `ScenarioIndex`, `ScenarioUser`, `ScenarioSource`.
- `STORE.FIT_PARMS`: The ModelType="TMODEL - SEIR - FIT" stores parameter estimates from the fit in `STORE.FIT_PARMS` Links to other files on the columns `ModelType` and the columns: `ScenarioIndex`, `ScenarioUser`, `ScenarioSource`.

**IMPORTANT NOTE:** 
- `STORE.MODEL_FINAL` stores each scenario and each model type with 1 row per day. Make sure you are viewing the results for a single scenario and single model type by filtering on the variables `ScenarioNameUnique` and `ModelType`

# Notes on Model Types
This code computes SIR and SEIR models with different methods and different parameterizations, as described in the following. 

The output file, MODEL_FINAL, uses the column ModelType to differentiate output from each of the following setups:
- **ModelType = 'DS - SIR'**
    - Fits a SIR model with Data Step
    - Initial values of `&SocialDistancing` contribute to `BETA` and then `&ISOChangeDate` used to step Beta down using `&SocialDistancingChange` at the specified date.  Similarly, `&ISOChangeDateTwo` and `&SocialDistancingChangeTwo` are and additional step down.
    - An internal parameter, `&BETA_DECAY`, is used to adjust `BETA` each day.  It is currently set to 0.
- **ModelType = 'DS - SEIR'**
    - Fits an SEIR model with Data Step
    - Initial values of `&SocialDistancing` contribute to `BETA` and then `&ISOChangeDate` used to step Beta down using `&SocialDistancingChange` at the specified date.  Similarly, `&ISOChangeDateTwo` and `&SocialDistancingChangeTwo` are and additional step down.
    - An internal parameter, `&BETA_DECAY`, is used to adjust `BETA` each day.  It is currently set to 0.
- **ModelType = 'TMODEL - SEIR'**
    - Fits an SEIR model with PROC (T)MODEL 
    - The `BETA` parameter incorporates different `R0` parameters for each phase as defined by: before `&ISOChangeDate`, starting on `&ISOChangeDateTwo`, the period between these two
- **ModelType = 'TMODEL - SIR'**
    - Fits an SEIR model with PROC (T)MODEL 
    - The `BETA` parameter incorporates different `R0` parameters for each phase as defined by: before `&ISOChangeDate`, starting on `&ISOChangeDateTwo`, the period between these two
- **ModelType = 'TMODEL - SEIR - FIT'**
    - This is a prototype for using a data feed of daily case counts from a geographical region.  In this prototype case it is a region of the state of Ohio in the United States.
        - The feed is stored in `STORE.FIT_INPUT`.  You could replace the data in the file with data from your region of analysis.
    - Fits a SEIR model with PROC (T)MODEL 
    - Uses input data to fit cumulative cases by day and stores the predictions in `STORE.FIT_PRED` as well as the parameter estimates in `STORE.FIT_PARMS`
    - The fitted model is used to solve the specification of the SEIR model.