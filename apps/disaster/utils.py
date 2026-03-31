"""
Utility functions and classes for disaster prediction
"""
import os
import pickle
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, RandomForestRegressor
from sklearn.svm import SVC, SVR
from sklearn.linear_model import LogisticRegression, Ridge, Lasso
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import (accuracy_score, f1_score, precision_score, recall_score,
                             roc_auc_score, mean_squared_error, mean_absolute_error, 
                             r2_score, explained_variance_score)
from imblearn.over_sampling import SMOTE
import warnings
import logging

logger = logging.getLogger(__name__)
warnings.filterwarnings('ignore')

try:
    import xgboost as xgb
    XGBOOST_AVAILABLE = True
except ImportError:
    XGBOOST_AVAILABLE = False


class DisasterPredictor:
    """Enhanced disaster prediction system with ML models"""
    
    def __init__(self):
        self.classification_models = {}
        self.best_classification_model = None
        self.best_classification_model_name = None
        
        self.regression_models = {}
        self.best_regression_model = None
        self.best_regression_model_name = None
        
        self.scaler = StandardScaler()
        self.regression_scaler = StandardScaler()
        self.label_encoder = LabelEncoder()
        self.feature_columns = ['latitude', 'longitude']
        self.classification_results = {}
        self.regression_results = {}
        self.quick_mode = False
        self.test_data = None
        self.individual_datasets = {}
    
    def validate_and_clean_data(self, df):
        """Validate and clean the dataset"""
        df_clean = df.copy()
        
        # Ensure latitude is within valid range
        df_clean = df_clean[(df_clean['latitude'] >= -90) & (df_clean['latitude'] <= 90)]
        
        # Ensure longitude is within valid range
        df_clean = df_clean[(df_clean['longitude'] >= -180) & (df_clean['longitude'] <= 180)]
        
        # Ensure magnitude is positive
        df_clean = df_clean[df_clean['mag'] > 0]
        
        # Remove NaN values
        df_clean = df_clean.dropna()
        
        return df_clean
    
    def remove_outliers_iqr(self, df, columns):
        """Remove outliers using IQR method"""
        df_clean = df.copy()
        for column in columns:
            if column in df_clean.columns:
                df_clean[column] = pd.to_numeric(df_clean[column], errors='coerce')
                df_clean = df_clean.dropna(subset=[column])
                
                if len(df_clean) > 0:
                    Q1 = df_clean[column].quantile(0.25)
                    Q3 = df_clean[column].quantile(0.75)
                    IQR = Q3 - Q1
                    lower_bound = Q1 - 1.5 * IQR
                    upper_bound = Q3 + 1.5 * IQR
                    df_clean = df_clean[(df_clean[column] >= lower_bound) & (df_clean[column] <= upper_bound)]
        return df_clean
    
    def get_risk_level(self, magnitude, disaster_type):
        """Convert magnitude to risk level based on disaster type"""
        if disaster_type == 'earthquake':
            if magnitude >= 7.0:
                return "High"
            elif magnitude >= 5.0:
                return "Medium"
            else:
                return "Low"
        elif disaster_type == 'flood':
            if magnitude >= 4.0:
                return "High"
            elif magnitude >= 2.5:
                return "Medium"
            else:
                return "Low"
        else:  # cyclone
            if magnitude >= 4.0:
                return "High"
            elif magnitude >= 2.5:
                return "Medium"
            else:
                return "Low"
    
    def load_and_preprocess_data(self, data_dir):
        """Load and preprocess disaster datasets"""
        try:
            # Check if files exist in data directory
            earthquake_file = os.path.join(data_dir, 'earthquakeUSCS.csv')
            flood_file = os.path.join(data_dir, 'flood_risk_dataset_india.csv')
            cyclone_file = os.path.join(data_dir, 'pacific.csv')
            
            if not all(os.path.exists(f) for f in [earthquake_file, flood_file, cyclone_file]):
                logger.warning("Not all data files found. Using synthetic data.")
                return self.create_synthetic_data()
            
            # Load datasets
            earthquake_df = pd.read_csv(earthquake_file)
            flood_df = pd.read_csv(flood_file)
            cyclone_df = pd.read_csv(cyclone_file)
            
            # Process earthquake data
            earthquake_processed = earthquake_df[['latitude', 'longitude', 'mag']].copy()
            earthquake_processed['disaster_type'] = 'earthquake'
            earthquake_processed['latitude'] = pd.to_numeric(earthquake_processed['latitude'], errors='coerce')
            earthquake_processed['longitude'] = pd.to_numeric(earthquake_processed['longitude'], errors='coerce')
            earthquake_processed['mag'] = pd.to_numeric(earthquake_processed['mag'], errors='coerce')
            earthquake_processed = earthquake_processed.dropna()
            self.individual_datasets['earthquake'] = earthquake_processed.copy()
            
            # Process flood data
            if 'Latitude' in flood_df.columns and 'Longitude' in flood_df.columns:
                flood_processed = flood_df[['Latitude', 'Longitude']].copy()
                flood_processed.columns = ['latitude', 'longitude']
            else:
                flood_processed = pd.DataFrame({'latitude': [], 'longitude': []})
            
            flood_processed['disaster_type'] = 'flood'
            flood_processed['latitude'] = pd.to_numeric(flood_processed['latitude'], errors='coerce')
            flood_processed['longitude'] = pd.to_numeric(flood_processed['longitude'], errors='coerce')
            flood_processed['mag'] = np.random.uniform(1, 5, len(flood_processed))
            flood_processed = flood_processed.dropna()
            self.individual_datasets['flood'] = flood_processed.copy()
            
            # Process cyclone data
            if 'Latitude' in cyclone_df.columns and 'Longitude' in cyclone_df.columns:
                cyclone_processed = cyclone_df[['Latitude', 'Longitude']].copy()
                cyclone_columns = cyclone_df.columns.tolist()
                magnitude_col = [col for col in cyclone_columns if 'wind' in col.lower() or 'mag' in col.lower()]
                if magnitude_col:
                    cyclone_processed['mag'] = cyclone_df[magnitude_col[0]]
                else:
                    cyclone_processed['mag'] = np.random.uniform(1, 5, len(cyclone_processed))
            else:
                cyclone_processed = pd.DataFrame({'latitude': [], 'longitude': [], 'mag': []})
            
            cyclone_processed.columns = ['latitude', 'longitude', 'mag'] if len(cyclone_processed.columns) == 3 else cyclone_processed.columns
            cyclone_processed['disaster_type'] = 'cyclone'
            cyclone_processed['latitude'] = pd.to_numeric(cyclone_processed['latitude'], errors='coerce')
            cyclone_processed['longitude'] = pd.to_numeric(cyclone_processed['longitude'], errors='coerce')
            cyclone_processed['mag'] = pd.to_numeric(cyclone_processed['mag'], errors='coerce')
            cyclone_processed = cyclone_processed.dropna()
            self.individual_datasets['cyclone'] = cyclone_processed.copy()
            
            # Combine datasets
            combined_df = pd.concat([earthquake_processed, flood_processed, cyclone_processed], ignore_index=True)
            combined_df = self.validate_and_clean_data(combined_df)
            combined_df = self.remove_outliers_iqr(combined_df, ['latitude', 'longitude', 'mag'])
            
            if len(combined_df) == 0:
                return self.create_synthetic_data()
            
            return combined_df
            
        except Exception as e:
            logger.error(f"Error loading data: {e}. Using synthetic data.")
            return self.create_synthetic_data()
    
    def create_synthetic_data(self, n_samples=1000):
        """Create synthetic disaster data for demonstration"""
        np.random.seed(42)
        
        data = []
        
        # Earthquake data
        for _ in range(n_samples // 3):
            lat = np.random.uniform(-60, 60)
            lon = np.random.uniform(-180, 180)
            mag = np.random.uniform(1, 9)
            data.append([lat, lon, mag, 'earthquake'])
        
        # Flood data
        for _ in range(n_samples // 3):
            lat = np.random.uniform(-50, 50)
            lon = np.random.uniform(-150, 150)
            mag = np.random.uniform(1, 5)
            data.append([lat, lon, mag, 'flood'])
        
        # Cyclone data
        for _ in range(n_samples // 3):
            lat = np.random.uniform(-30, 30)
            lon = np.random.uniform(-180, 180)
            mag = np.random.uniform(1, 5)
            data.append([lat, lon, mag, 'cyclone'])
        
        df = pd.DataFrame(data, columns=['latitude', 'longitude', 'mag', 'disaster_type'])
        
        # Store individual datasets
        self.individual_datasets['earthquake'] = df[df['disaster_type'] == 'earthquake'].copy()
        self.individual_datasets['flood'] = df[df['disaster_type'] == 'flood'].copy()
        self.individual_datasets['cyclone'] = df[df['disaster_type'] == 'cyclone'].copy()
        
        return df
    
    def train_classification_models(self, df):
        """Train classification models"""
        X = df[['latitude', 'longitude']].values
        y = df['disaster_type'].values
        
        y_encoded = self.label_encoder.fit_transform(y)
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
        )
        
        # Apply SMOTE
        try:
            smote = SMOTE(random_state=42)
            X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)
        except Exception as e:
            logger.warning(f"SMOTE failed: {e}")
            X_train_smote, y_train_smote = X_train, y_train
        
        X_train_scaled = self.scaler.fit_transform(X_train_smote)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Define models
        models_params = {
            'Random Forest': {
                'model': RandomForestClassifier(random_state=42, n_jobs=-1, n_estimators=100),
                'params': {'max_depth': [10, 20], 'min_samples_split': [2, 5]}
            },
            'Logistic Regression': {
                'model': LogisticRegression(random_state=42, max_iter=1000, n_jobs=-1),
                'params': {'C': [0.1, 1, 10]}
            },
        }
        
        if not self.quick_mode:
            models_params.update({
                'SVM': {
                    'model': SVC(random_state=42, probability=True),
                    'params': {'C': [0.1, 1], 'gamma': ['scale']}
                },
                'Gradient Boosting': {
                    'model': GradientBoostingClassifier(random_state=42),
                    'params': {'n_estimators': [50, 100], 'learning_rate': [0.1]}
                },
            })
        
        best_score = 0
        for name, config in models_params.items():
            try:
                grid_search = GridSearchCV(
                    config['model'],
                    config['params'],
                    cv=3,
                    scoring='accuracy',
                    n_jobs=-1,
                    verbose=0
                )
                
                grid_search.fit(X_train_scaled, y_train_smote)
                best_model = grid_search.best_estimator_
                
                y_pred = best_model.predict(X_test_scaled)
                accuracy = accuracy_score(y_test, y_pred)
                
                self.classification_results[name] = {
                    'model': best_model,
                    'accuracy': accuracy,
                    'f1_score': f1_score(y_test, y_pred, average='weighted'),
                    'precision': precision_score(y_test, y_pred, average='weighted'),
                    'recall': recall_score(y_test, y_pred, average='weighted'),
                }
                
                self.classification_models[name] = best_model
                
                if accuracy > best_score:
                    best_score = accuracy
                    self.best_classification_model = best_model
                    self.best_classification_model_name = name
                    
            except Exception as e:
                logger.error(f"Error training {name}: {e}")
        
        return X_test_scaled, y_test
    
    def train_regression_models(self, df):
        """Train regression models"""
        X = df[['latitude', 'longitude']].values
        y = df['mag'].values
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        X_train_scaled = self.regression_scaler.fit_transform(X_train)
        X_test_scaled = self.regression_scaler.transform(X_test)
        
        models_params = {
            'Random Forest Regressor': {
                'model': RandomForestRegressor(random_state=42, n_jobs=-1),
                'params': {'n_estimators': [100], 'max_depth': [10, 20]}
            },
            'Ridge Regression': {
                'model': Ridge(random_state=42),
                'params': {'alpha': [0.1, 1, 10]}
            },
        }
        
        if not self.quick_mode:
            models_params.update({
                'SVR': {
                    'model': SVR(),
                    'params': {'C': [0.1, 1], 'gamma': ['scale']}
                },
                'Lasso Regression': {
                    'model': Lasso(random_state=42),
                    'params': {'alpha': [0.1, 1]}
                },
            })
        
        if XGBOOST_AVAILABLE and not self.quick_mode:
            models_params['XGBoost'] = {
                'model': xgb.XGBRegressor(random_state=42, n_jobs=-1),
                'params': {'n_estimators': [100], 'max_depth': [3, 5]}
            }
        
        best_score = -np.inf
        for name, config in models_params.items():
            try:
                grid_search = GridSearchCV(
                    config['model'],
                    config['params'],
                    cv=3,
                    scoring='r2',
                    n_jobs=-1,
                    verbose=0
                )
                
                grid_search.fit(X_train_scaled, y_train)
                best_model = grid_search.best_estimator_
                
                y_pred = best_model.predict(X_test_scaled)
                r2 = r2_score(y_test, y_pred)
                
                self.regression_results[name] = {
                    'model': best_model,
                    'mse': mean_squared_error(y_test, y_pred),
                    'mae': mean_absolute_error(y_test, y_pred),
                    'rmse': np.sqrt(mean_squared_error(y_test, y_pred)),
                    'r2': r2,
                }
                
                self.regression_models[name] = best_model
                
                if r2 > best_score:
                    best_score = r2
                    self.best_regression_model = best_model
                    self.best_regression_model_name = name
                    
            except Exception as e:
                logger.error(f"Error training {name}: {e}")
        
        return X_test_scaled, y_test
    
    def predict_disaster(self, latitude, longitude, magnitude=None):
        """Predict disaster type and magnitude"""
        if self.best_classification_model is None or self.best_regression_model is None:
            return None, None, None
        
        input_data = np.array([[latitude, longitude]])
        
        # Predict disaster type
        input_scaled = self.scaler.transform(input_data)
        disaster_type_encoded = self.best_classification_model.predict(input_scaled)[0]
        disaster_type = self.label_encoder.inverse_transform([disaster_type_encoded])[0]
        
        # Predict magnitude if not provided
        input_scaled_reg = self.regression_scaler.transform(input_data)
        predicted_magnitude = self.best_regression_model.predict(input_scaled_reg)[0]
        
        # Get risk level
        risk_level = self.get_risk_level(predicted_magnitude, disaster_type)
        
        return disaster_type, predicted_magnitude, risk_level
    
    def save_models(self, filepath):
        """Save trained models"""
        model_data = {
            'classification_model': self.best_classification_model,
            'regression_model': self.best_regression_model,
            'scaler': self.scaler,
            'regression_scaler': self.regression_scaler,
            'label_encoder': self.label_encoder,
            'classification_model_name': self.best_classification_model_name,
            'regression_model_name': self.best_regression_model_name,
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
        
        return filepath
    
    def load_models(self, filepath):
        """Load pre-trained models"""
        try:
            with open(filepath, 'rb') as f:
                model_data = pickle.load(f)
            
            self.best_classification_model = model_data['classification_model']
            self.best_regression_model = model_data['regression_model']
            self.scaler = model_data['scaler']
            self.regression_scaler = model_data['regression_scaler']
            self.label_encoder = model_data['label_encoder']
            self.best_classification_model_name = model_data['classification_model_name']
            self.best_regression_model_name = model_data['regression_model_name']
            
            return True
        except Exception as e:
            logger.error(f"Error loading models: {e}")
            return False
