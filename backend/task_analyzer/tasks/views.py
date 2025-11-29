from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import TaskSerializer
from .scoring import calculate_score, detect_cycle

class AnalyzeTasks(APIView):
    """
    POST /api/tasks/analyze/
    Accepts JSON array of tasks and optional query param ?strategy=fastest|impact|deadline|smart
    Returns tasks sorted by calculated score (descending) with score & explanation.
    """
    def post(self, request):
        strategy = request.query_params.get('strategy', 'smart')
        data = request.data
        if not isinstance(data, list):
            return Response({'detail': 'Expected a JSON array of tasks.'}, status=status.HTTP_400_BAD_REQUEST)

        # Validate each task quickly
        serializer = TaskSerializer(data=data, many=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        tasks = serializer.validated_data

        # Detect circular dependencies
        if detect_cycle(tasks):
            # We'll still score but flag tasks in response
            cycle_flag = True
        else:
            cycle_flag = False

        results = []
        for t in tasks:
            score, explanation = calculate_score(t, tasks, strategy=strategy)
            out = dict(t)
            out['score'] = score
            out['explanation'] = explanation
            results.append(out)

        results_sorted = sorted(results, key=lambda x: x['score'], reverse=True)
        return Response({'cycle_detected': cycle_flag, 'strategy': strategy, 'tasks': results_sorted})

class SuggestTasks(APIView):
    """
    GET /api/tasks/suggest/?strategy=...
    Provide top 3 tasks (from posted tasks) or accepts tasks query param as JSON-encoded string.
    """
    def post(self, request):
        # Accept tasks in body or fall back to query param
        strategy = request.query_params.get('strategy', 'smart')
        data = request.data
        if not isinstance(data, list):
            return Response({'detail': 'POST a JSON array of tasks to get suggestions.'}, status=status.HTTP_400_BAD_REQUEST)
        serializer = TaskSerializer(data=data, many=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        tasks = serializer.validated_data
        results = []
        for t in tasks:
            score, explanation = calculate_score(t, tasks, strategy=strategy)
            out = dict(t)
            out['score'] = score
            out['explanation'] = explanation
            results.append(out)
        results_sorted = sorted(results, key=lambda x: x['score'], reverse=True)[:3]
        # Add human-friendly reason
        for r in results_sorted:
            r['reason'] = f"Selected because {r['explanation']}"
        return Response({'strategy': strategy, 'suggestions': results_sorted})
