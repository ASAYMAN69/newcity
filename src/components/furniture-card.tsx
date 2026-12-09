import type { Furniture } from '@/lib/data';
import { CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { Sofa, Store } from 'lucide-react';
import { placeholderImages } from '@/lib/data';
import { EntityCardLink, ListingCard, MediaFigure, RatingBadge } from './cards/shared';

type FurnitureCardProps = {
  furniture: Furniture;
};

export function FurnitureCard({ furniture }: FurnitureCardProps) {
  const placeholder = placeholderImages.find(p => p.id === `furniture-${furniture.id}`);
  return (
    <EntityCardLink href={`/furniture/${furniture.id}`}>
      <ListingCard>
        <CardHeader className="p-0">
          <MediaFigure
            src={placeholder?.imageUrl || furniture.images[0]}
            alt={`Photo of ${furniture.name}`}
            imageHint={placeholder?.imageHint || 'modern furniture'}
          />
          <div className="p-4 pb-0">
            <CardTitle className="tracking-tight text-foreground">
              {furniture.name}
            </CardTitle>
            <p className="text-lg font-semibold">৳{furniture.price.toLocaleString()}</p>
          </div>
        </CardHeader>
        <CardContent className="p-4 flex-grow">
          <div className="space-y-3">
            <div className="flex items-center gap-2">
              <Sofa aria-hidden="true" className="h-4 w-4 text-muted-foreground" />
              <span className="text-md font-semibold">{furniture.type}</span>
            </div>
             <div className="flex items-center gap-2">
                <Store aria-hidden="true" className="h-4 w-4 text-muted-foreground" />
                <span className="text-sm font-medium text-muted-foreground">{furniture.storeName}</span>
            </div>
          </div>
        </CardContent>
        <CardFooter className="p-4 pt-0">
          <RatingBadge rating={furniture.rating} />
        </CardFooter>
      </ListingCard>
    </EntityCardLink>
  );
}
