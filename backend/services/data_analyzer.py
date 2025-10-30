import pandas as pd
import numpy as np
import json
import io
import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, Any
import uuid

class DataAnalyzer:
    """
    Automated data analysis and visualization service
    """
    
    def __init__(self):
        self.data_cache = {}
    
    def analyze_file(self, file, file_ext):
        """
        Analyze CSV or JSON file
        """
        # Read data
        if file_ext == '.csv':
            df = pd.read_csv(io.BytesIO(file.read()))
        elif file_ext == '.json':
            content = file.read().decode('utf-8')
            data = json.loads(content)
            df = pd.DataFrame(data) if isinstance(data, list) else pd.json_normalize(data)
        else:
            raise ValueError("Unsupported file type")
        
        # Store in cache
        data_id = str(uuid.uuid4())
        self.data_cache[data_id] = df
        
        # Generate analysis
        summary = self._generate_summary(df)
        charts = self._generate_charts(df)
        insights = self._generate_insights(df)
        
        return {
            'data_id': data_id,
            'summary': summary,
            'charts': charts,
            'insights': insights
        }
    
    def _generate_summary(self, df):
        """
        Generate statistical summary
        """
        summary = {
            'rows': len(df),
            'columns': len(df.columns),
            'column_names': df.columns.tolist(),
            'dtypes': df.dtypes.astype(str).to_dict(),
            'missing_values': df.isnull().sum().to_dict(),
            'numeric_summary': {}
        }
        
        # Numeric columns summary
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            summary['numeric_summary'][col] = {
                'mean': float(df[col].mean()),
                'median': float(df[col].median()),
                'std': float(df[col].std()),
                'min': float(df[col].min()),
                'max': float(df[col].max())
            }
        
        return summary
    
    def _generate_charts(self, df):
        """
        Auto-generate visualizations
        """
        charts = []
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        # 1. Distribution plots for numeric columns (first 2)
        for col in numeric_cols[:2]:
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=df[col], name=col))
            fig.update_layout(
                title=f'Distribution of {col}',
                xaxis_title=col,
                yaxis_title='Frequency'
            )
            charts.append({
                'type': 'histogram',
                'data': fig.to_dict()['data'],
                'layout': fig.to_dict()['layout']
            })
        
        # 2. Correlation heatmap if multiple numeric columns
        if len(numeric_cols) >= 2:
            corr_matrix = df[numeric_cols].corr()
            fig = go.Figure(data=go.Heatmap(
                z=corr_matrix.values,
                x=corr_matrix.columns,
                y=corr_matrix.columns,
                colorscale='RdBu',
                zmid=0
            ))
            fig.update_layout(title='Correlation Matrix')
            charts.append({
                'type': 'heatmap',
                'data': fig.to_dict()['data'],
                'layout': fig.to_dict()['layout']
            })
        
        # 3. Bar chart for first categorical column
        if categorical_cols:
            col = categorical_cols[0]
            value_counts = df[col].value_counts().head(10)
            fig = go.Figure()
            fig.add_trace(go.Bar(x=value_counts.index, y=value_counts.values))
            fig.update_layout(
                title=f'Top 10 {col} Values',
                xaxis_title=col,
                yaxis_title='Count'
            )
            charts.append({
                'type': 'bar',
                'data': fig.to_dict()['data'],
                'layout': fig.to_dict()['layout']
            })
        
        # 4. Scatter plot for first two numeric columns
        if len(numeric_cols) >= 2:
            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=df[numeric_cols[0]],
                y=df[numeric_cols[1]],
                mode='markers',
                marker=dict(size=5, opacity=0.6)
            ))
            fig.update_layout(
                title=f'{numeric_cols[0]} vs {numeric_cols[1]}',
                xaxis_title=numeric_cols[0],
                yaxis_title=numeric_cols[1]
            )
            charts.append({
                'type': 'scatter',
                'data': fig.to_dict()['data'],
                'layout': fig.to_dict()['layout']
            })
        
        return charts
    
    def _generate_insights(self, df):
        """
        Generate AI insights
        """
        insights = []
        
        # Data shape insight
        insights.append(f"Dataset contains {len(df)} rows and {len(df.columns)} columns")
        
        # Missing data insight
        missing = df.isnull().sum()
        if missing.sum() > 0:
            cols_with_missing = missing[missing > 0]
            insights.append(f"Found missing values in {len(cols_with_missing)} columns: {', '.join(cols_with_missing.index.tolist())}")
        
        # Numeric insights
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        if len(numeric_cols) > 0:
            insights.append(f"Identified {len(numeric_cols)} numeric columns for statistical analysis")
            
            # Highest correlation
            if len(numeric_cols) >= 2:
                corr_matrix = df[numeric_cols].corr()
                # Get highest correlation (excluding diagonal)
                corr_matrix_masked = corr_matrix.where(np.triu(np.ones(corr_matrix.shape), k=1).astype(bool))
                max_corr = corr_matrix_masked.max().max()
                if max_corr > 0.7:
                    max_pair = corr_matrix_masked.stack().idxmax()
                    insights.append(f"Strong correlation ({max_corr:.2f}) found between {max_pair[0]} and {max_pair[1]}")
        
        # Categorical insights
        categorical_cols = df.select_dtypes(include=['object']).columns
        if len(categorical_cols) > 0:
            insights.append(f"Found {len(categorical_cols)} categorical columns")
            for col in categorical_cols[:2]:
                unique_count = df[col].nunique()
                insights.append(f"Column '{col}' has {unique_count} unique values")
        
        return insights
    
    def query_data(self, query, data_id):
        """
        Answer natural language queries about data
        """
        if data_id not in self.data_cache:
            return {'error': 'Data not found'}
        
        df = self.data_cache[data_id]
        
        # Simple query processing (can be enhanced with NLP)
        query_lower = query.lower()
        
        # Example queries
        if 'highest' in query_lower or 'maximum' in query_lower:
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 0:
                col = numeric_cols[0]
                max_val = df[col].max()
                max_idx = df[col].idxmax()
                return {
                    'answer': f"The highest value in {col} is {max_val}",
                    'details': df.iloc[max_idx].to_dict()
                }
        
        elif 'average' in query_lower or 'mean' in query_lower:
            numeric_cols = df.select_dtypes(include=[np.number]).columns
            if len(numeric_cols) > 0:
                col = numeric_cols[0]
                mean_val = df[col].mean()
                return {
                    'answer': f"The average value of {col} is {mean_val:.2f}"
                }
        
        return {
            'answer': f"I analyzed your data with {len(df)} rows and {len(df.columns)} columns. Please ask specific questions about the data."
        }
