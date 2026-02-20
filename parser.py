import re


class SimpleParser:
    
    def parse(self, sql):
        sql = sql.strip()
        plan = []
        
        # Step 1: SCAN
        table = self._extract_table(sql)
        plan.append({'operation': 'SCAN', 'table': table})
        
        # Step 2: FILTER
        conditions = self._extract_where(sql)
        for cond_str in conditions:
            cond_func = self._build_condition(cond_str)
            plan.append({'operation': 'FILTER', 'condition': cond_func})
        
        # Step 3: PROJECT
        columns = self._extract_columns(sql)
        if columns != ['*']:
            plan.append({'operation': 'PROJECT', 'columns': columns})
        
        return plan
    
    def _extract_table(self, sql):
        # Find WHERE position (or end of string)
        where_index = sql.upper().find('WHERE')
        if where_index == -1:
            where_index = len(sql)
        
        # Get part between FROM and WHERE
        from_index = sql.upper().find('FROM') + 4
        table_name = sql[from_index:where_index].strip()
        
        return table_name
    
    def _extract_columns(self, sql):
        # Get text between SELECT and FROM
        from_index = sql.upper().find('FROM')
        select_index = sql.upper().find('SELECT') + 6
        
        select_part = sql[select_index:from_index].strip()
        
        if select_part == '*':
            return ['*']
        
        # Split by comma
        columns = [col.strip() for col in select_part.split(',')]
        return columns
    
    def _extract_where(self, sql):
        if 'WHERE' not in sql.upper():
            return []
        
        # Get everything after WHERE
        where_index = sql.upper().find('WHERE') + 5
        where_part = sql[where_index:].strip()
        
        # Split by AND
        where_part = where_part.replace(' AND ', '|||').replace(' and ', '|||')
        conditions = [cond.strip() for cond in where_part.split('|||')]
        
        return conditions
    
    def _build_condition(self, condition_str):
        # Find operator
        operators = ['>=', '<=', '!=', '>', '<', '=']
        
        column = None
        operator = None
        value_str = None
        
        for op in operators:
            if op in condition_str:
                parts = condition_str.split(op)
                column = parts[0].strip()
                value_str = parts[1].strip()
                operator = op
                break
        
        # Convert = to ==
        if operator == '=':
            operator = '=='
        
        # Parse value
        if (value_str.startswith("'") and value_str.endswith("'")) or \
           (value_str.startswith('"') and value_str.endswith('"')):
            # String value
            value = value_str[1:-1]
        else:
            # Numeric value
            try:
                value = int(value_str)
            except:
                value = float(value_str)
        
        # Return lambda
        return lambda row, col=column, val=value, op=operator: self._compare(row[col], op, val)
    
    def _compare(self, left, operator, right):
        if operator == '==':
            return left == right
        elif operator == '>':
            return left > right
        elif operator == '<':
            return left < right
        elif operator == '>=':
            return left >= right
        elif operator == '<=':
            return left <= right
        elif operator == '!=':
            return left != right
        return False


# Tests remain the same...