import type { Caterer } from '@/lib/data';
import { CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { MapPin, Utensils } from 'lucide-react';
import { placeholderImages } from '@/lib/data';
import { EntityCardLink, ListingCard, MediaFigure, RatingBadge } from './cards/shared';

type CateringCardProps = {
  caterer: Caterer;
};

export function CateringCard({ caterer }: CateringCardProps) {
  const placeholder = placeholderImages.find(p => p.id === `caterer-${caterer.id}`);
  return (
    <EntityCardLink href={`/catering/${caterer.id}`}>
      <ListingCard>
        <CardHeader className="p-0">
          <MediaFigure
            src={placeholder?.imageUrl || caterer.images[0]}
            alt={`Food from ${caterer.name}`}
            imageHint={placeholder?.imageHint || 'food catering'}
          />
          <div className="p-4 pb-0">
            <CardTitle className="tracking-tight text-foreground">
              {caterer.name}
            </CardTitle>
            <p className="text-lg font-semibold">৳{caterer.price_per_meal.toLocaleString()}/meal</p>
          </div>
        </CardHeader>
        <CardContent className="p-4 flex-grow">
          <div className="space-y-3">
            <div className="flex items-center gap-2">
              <Utensils aria-hidden="true" className="h-4 w-4 text-muted-foreground" />
              <span className="text-md font-semibold">{caterer.cuisine}</span>
            </div>
            <div className="flex items-center gap-2">
              <MapPin aria-hidden="true" className="h-4 w-4 text-muted-foreground" />
              <span className="text-md font-semibold">{caterer.location}</span>
            </div>
            <CardDescription className="text-sm text-muted-foreground line-clamp-2">
              {caterer.description}
            </CardDescription>
          </div>
        </CardContent>
        <CardFooter className="p-4 pt-0">
          <RatingBadge rating={caterer.rating} />
        </CardFooter>
      </ListingCard>
    </EntityCardLink>
  );
}
