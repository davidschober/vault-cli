from datetime import datetime
from typing import List, Optional, Dict
from pydantic import BaseModel, Field

class Collection(BaseModel):
    collection_id: str
    collection_name: str
    file_count: int
    size: int
    created_at: Optional[datetime] = None

class CollectionList(BaseModel):
    results: List[Collection]
    next_cursor: Optional[str] = None

class Deposit(BaseModel):
    deposit_id: str
    collection_id: str
    collection_name: str
    user: str
    state: str
    size: int
    created_at: datetime

class DepositList(BaseModel):
    results: List[Deposit]
    next_cursor: Optional[str] = None

class FileItem(BaseModel):
    file_id: str
    path: str
    size: int
    type: str
    created_at: datetime
    file_count: Optional[int] = None
    md5: Optional[str] = None
    sha1: Optional[str] = None
    sha256: Optional[str] = None
    permalink: Optional[str] = None

class FileList(BaseModel):
    results: List[FileItem]
    next_cursor: Optional[str] = None

class ReplicaCheck(BaseModel):
    replica_id: str
    check_id: str
    checked_at: datetime
    storage_backend: str
    outcome: str

class FixityFileResult(BaseModel):
    id: str
    path: str
    size: int
    replica_checks: List[ReplicaCheck]

class FixityReportSummary(BaseModel):
    report_id: str
    collection_id: str
    collection_name: str
    file_count: int
    error_count: int
    created_at: datetime

class FixityReportList(BaseModel):
    results: List[FixityReportSummary]
    next_cursor: Optional[str] = None

class FixityReportDetail(BaseModel):
    report_id: str
    report: Dict # We keep it flexible for now, or define a nested model if needed
    # Better to define the full report structure if we want a nice library
    
class DetailedFixityReport(BaseModel):
    collection_id: str
    collection_name: str
    generated_at: datetime
    file_count: int
    total_size: int
    outcome_counts: Dict[str, int]
    files: List[FixityFileResult]

class FixityDetailResponse(BaseModel):
    report_id: str
    report: DetailedFixityReport
