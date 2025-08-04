# # api/utils.py

# from rest_framework.response import Response
# from rest_framework import status

# def role_required(allowed_roles=[]):
#     def decorator(view_func):
#         def _wrapped_view(request, *args, **kwargs):
#             user = request.user
#             if not user.is_authenticated:
#                 return Response({'detail': 'Authentication required'}, status=status.HTTP_401_UNAUTHORIZED)
#             if user.role not in allowed_roles:
#                 return Response({'detail': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
#             return view_func(request, *args, **kwargs)
#         return _wrapped_view
#     return decorator


# # -------------------------------------------------------------------------------
# # watchlist/utils.py
# import requests
# from django.conf import settings




# def check_watchlist(name):
#     url = "https://api.opensanctions.org/match/"  # NOTE the trailing slash
#     headers = {
#         "Authorization": f"ApiKey {settings.OPEN_SANCTIONS_API_KEY}",
#         "Content-Type": "application/json"
#     }
#     data = {"name": name}

#     response = requests.post(url, headers=headers, json=data)

#     print("STATUS:", response.status_code)
#     print("RESPONSE:", response.text)

#     if response.status_code == 200:
#         results = response.json().get("results", [])
#         return [
#             {
#                 "name": res.get("caption"),
#                 "id": res.get("id"),
#                 "dataset": res.get("dataset"),
#                 "score": res.get("score"),
#                 "sources": res.get("sources"),
#             }
#             for res in results if res.get("score", 0) > 0.2  # lowered threshold
#         ]
#     return []



# api/utils.py

import requests
from django.conf import settings
from rest_framework.response import Response
from rest_framework import status

# ---------------------------------------------------------------------------
# Role-based access control decorator

def check_watchlist(name):
    """
    Match a person's name against OpenSanctions watchlists (e.g., 'default').
    Returns matches with score > 0.2.
    """
    url = "https://api.opensanctions.org/match/default"  # or 'match/peps', 'match/sanctions'
    headers = {
        "Authorization": f"ApiKey {settings.OPEN_SANCTIONS_API_KEY}",
        "Content-Type": "application/json"
    }

    # Use correct query format based on OpenSanctions matching docs
    data = {
        "queries": {
            "query1": {
                "schema": "Person",
                "properties": {
                    "name": name
                }
            }
        }
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        print("STATUS:", response.status_code)
        print("RESPONSE:", response.text)

        # Ensure the response is valid and structured correctly
        if response.status_code == 200:
            response_json = response.json()

            # Defensive check to avoid NoneType errors
            query_response = response_json.get("responses", {}).get("query1", {})
            results = query_response.get("results", [])
            
            return [
                {
                    "name": res.get("caption"),
                    "id": res.get("id"),
                    "dataset": res.get("dataset"),
                    "score": res.get("score"),
                    "sources": res.get("sources"),
                }
                for res in results if res.get("score", 0) > 0.2
            ]
        else:
            print(f"❌ Watchlist API error: {response.status_code}, {response.text}")

    except requests.RequestException as e:
        print("❌ Watchlist request failed:", str(e))
    except Exception as e:
        print("❌ Unexpected error while processing watchlist:", str(e))

    # Return empty list if anything goes wrong
    return []
