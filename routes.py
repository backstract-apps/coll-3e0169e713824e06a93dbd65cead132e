from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/abhigyans/')
async def get_abhigyans(db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyans(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/abhigyans/id')
async def get_abhigyans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/abhigyans/')
async def post_abhigyans(raw_data: schemas.PostAbhigyans, db: Session = Depends(get_db)):
    try:
        return await service.post_abhigyans(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/abhigyans/id/')
async def put_abhigyans_id(raw_data: schemas.PutAbhigyansId, db: Session = Depends(get_db)):
    try:
        return await service.put_abhigyans_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/abhigyans/id')
async def delete_abhigyans_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_abhigyans_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/abhigyan_states/')
async def get_abhigyan_states(db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyan_states(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/abhigyan_states/id')
async def get_abhigyan_states_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyan_states_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/abhigyan_states/')
async def post_abhigyan_states(raw_data: schemas.PostAbhigyanStates, db: Session = Depends(get_db)):
    try:
        return await service.post_abhigyan_states(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/abhigyan_states/id/')
async def put_abhigyan_states_id(raw_data: schemas.PutAbhigyanStatesId, db: Session = Depends(get_db)):
    try:
        return await service.put_abhigyan_states_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/abhigyan_states/id')
async def delete_abhigyan_states_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_abhigyan_states_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/abhigyan_locations/')
async def get_abhigyan_locations(db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyan_locations(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/abhigyan_locations/id')
async def get_abhigyan_locations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyan_locations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/abhigyan_locations/')
async def post_abhigyan_locations(raw_data: schemas.PostAbhigyanLocations, db: Session = Depends(get_db)):
    try:
        return await service.post_abhigyan_locations(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/abhigyan_locations/id/')
async def put_abhigyan_locations_id(raw_data: schemas.PutAbhigyanLocationsId, db: Session = Depends(get_db)):
    try:
        return await service.put_abhigyan_locations_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/abhigyan_locations/id')
async def delete_abhigyan_locations_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_abhigyan_locations_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/abhigyan_events/')
async def get_abhigyan_events(db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyan_events(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/abhigyan_events/id')
async def get_abhigyan_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_abhigyan_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/abhigyan_events/')
async def post_abhigyan_events(raw_data: schemas.PostAbhigyanEvents, db: Session = Depends(get_db)):
    try:
        return await service.post_abhigyan_events(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/abhigyan_events/id/')
async def put_abhigyan_events_id(raw_data: schemas.PutAbhigyanEventsId, db: Session = Depends(get_db)):
    try:
        return await service.put_abhigyan_events_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/abhigyan_events/id')
async def delete_abhigyan_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_abhigyan_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

