class Planner:
    """Create an execution plan"""
    
    def plan(self, parsed_query):
        """
        Takes parsed query and creates execution steps
        Returns a plan (list of operations to perform)
        """
        plan = {
            'steps': [],
            'table': parsed_query['table'],
            'columns': parsed_query['columns']
        }
        
        # Step 1: Scan the table (get all rows)
        plan['steps'].append({
            'operation': 'SCAN',
            'table': parsed_query['table']
        })
        
        # Step 2: Filter (if WHERE clause exists)
        if parsed_query['where']:
            plan['steps'].append({
                'operation': 'FILTER',
                'condition': parsed_query['where']
            })
        
        # Step 3: Project (select specific columns)
        if parsed_query['columns'] != ['*']:
            plan['steps'].append({
                'operation': 'PROJECT',
                'columns': parsed_query['columns']
            })
        
        return plan

# Example usage:
planner = Planner()
plan = planner.plan(parsed)
print(plan)
# Shows the step-by-step plan to execute the query