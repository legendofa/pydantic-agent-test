from pydantic import BaseModel, Field
from typing import List

class FilterByBrand(BaseModel):
    """Filter fashion items by brand."""
    brand: str = Field(..., description="The brand to filter by.")

class FilterByPrice(BaseModel):
    """Filter fashion items by price range."""
    min_price: float = Field(..., description="The minimum price.")
    max_price: float = Field(..., description="The maximum price.")

class FilterBySeason(BaseModel):
    """Filter fashion items by season."""
    season: str = Field(..., description="The season to filter by (e.g., 'Summer', 'Winter').")

class SearchByImage(BaseModel):
    """Search for similar fashion items using an image."""
    image_path: str = Field(..., description="The path to the image file.")
