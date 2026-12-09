import type { BookStore } from '@/lib/data';
import { CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { MapPin } from 'lucide-react';
import { placeholderImages } from '@/lib/data';
import { EntityCardLink, ListingCard, MediaFigure, RatingBadge } from './cards/shared';

type BookStoreCardProps = {
  store: BookStore;
};

export function BookStoreCard({ store }: BookStoreCardProps) {
  const placeholder = placeholderImages.find(p => p.id === `book-store-${store.id}`);
  return (
    <EntityCardLink href={`/student-support/book-stores/${store.id}`}>
      <ListingCard>
        <CardHeader className="p-0">
          <MediaFigure
            src={placeholder?.imageUrl || store.images[0]}
            alt={`Photo of ${store.name}`}
            imageHint={placeholder?.imageHint || 'book store'}
          />
          <div className="p-4 pb-0">
            <CardTitle className="tracking-tight text-foreground">
              {store.name}
            </CardTitle>
          </div>
        </CardHeader>
        <CardContent className="p-4 flex-grow">
          <div className="space-y-3">
             <div className="flex items-center gap-2">
                <MapPin aria-hidden="true" className="h-4 w-4 text-muted-foreground" />
                <span className="text-sm font-medium text-muted-foreground">{store.location}</span>
            </div>
            <CardDescription className="text-sm text-muted-foreground line-clamp-2">
              {store.description}
            </CardDescription>
          </div>
        </CardContent>
        <CardFooter className="p-4 pt-0">
          <RatingBadge rating={store.rating} />
        </CardFooter>
      </ListingCard>
    </EntityCardLink>
  );
}
