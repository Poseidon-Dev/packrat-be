# Packrat API Structure

This directory contains the API implementation organized by application for better separation of concerns.

## Structure

```
api/
├── __init__.py
├── urls.py                 # Main API routing
├── v1/                     # API Version 1
│   ├── __init__.py
│   ├── urls.py            # V1 routing
│   ├── views.py            # V1 root view
│   └── assets/             # Assets application API
│       ├── __init__.py
│       ├── urls.py        # Assets routing
│       ├── views.py       # Assets views
│       └── serializers.py # Assets serializers
```

## API Endpoints

### Root API
- `GET /api/v1/` - API information and available endpoints

### Assets API
- `GET/POST /api/v1/assets/types/` - Asset types
- `GET/PUT/DELETE /api/v1/assets/types/{id}/` - Asset type detail
- `GET/POST /api/v1/assets/type-groups/` - Asset type groups
- `GET/PUT/DELETE /api/v1/assets/type-groups/{id}/` - Asset type group detail
- `GET/POST /api/v1/assets/statuses/` - Asset statuses
- `GET/PUT/DELETE /api/v1/assets/statuses/{id}/` - Asset status detail
- `GET/POST /api/v1/assets/status-groupings/` - Asset status groupings
- `GET/PUT/DELETE /api/v1/assets/status-groupings/{id}/` - Asset status grouping detail
- `GET/POST /api/v1/assets/models/` - Asset models
- `GET/PUT/DELETE /api/v1/assets/models/{id}/` - Asset model detail

## Adding New Applications

To add a new application API:

1. Create a new folder under `api/v1/{app_name}/`
2. Add `__init__.py`, `urls.py`, `views.py`, and `serializers.py`
3. Include the new app URLs in `api/v1/urls.py`
4. Update the API root view to include the new endpoints

This structure allows for:
- Clear separation of concerns
- Easy maintenance and testing
- Scalable API organization
- Independent app development
