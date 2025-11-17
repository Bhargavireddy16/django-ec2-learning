from celery import shared_task
import time
import logging

logger = logging.getLogger(__name__)

@shared_task
def process_item_async(item_id):
    """Sample async task to demonstrate Celery"""
    from .models import Item

    try:
        item = Item.objects.get(id=item_id)
        logger.info(f"Processing item: {item.title}")

        # Simulate some processing
        time.sleep(5)

        # Update item after processing
        item.is_published = True
        item.save()

        logger.info(f"Item {item.title} processed successfully")
        return f"Processed: {item.title}"
    except Item.DoesNotExist:
        logger.error(f"Item {item_id} not found")
        return f"Item {item_id} not found"
    except Exception as e:
        logger.error(f"Error processing item {item_id}: {str(e)}")
        raise