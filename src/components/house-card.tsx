import type { House } from '@/lib/data';
import { CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { MapPin, User } from 'lucide-react';
import { PlaceHolderImages } from '@/lib/placeholder-images';
import { EntityCardLink, ListingCard, MediaFigure, RatingBadge } from './cards/shared';

type HouseCardProps = {
  house: House;
};

export function HouseCard({ house }: HouseCardProps) {
  const placeholder = PlaceHolderImages.find(p => p.id === house.id.toString());
  return (
    <EntityCardLink href={`/rentals/${house.id}`} ariaLabel={`View rental in ${house.location}`}>
        <ListingCard>
        <CardHeader className="p-0">
            <MediaFigure
                src={placeholder?.imageUrl || house.images[0]}
                alt={`House in ${house.location}`}
                imageHint={placeholder?.imageHint || 'house exterior'}
            />
            <div className="p-4 pb-0">
            <CardTitle className="tracking-tight text-foreground">
                ৳{house.price.toLocaleString()}{house.type === 'monthly' ? '/month' : '/night'}
            </CardTitle>
            </div>
        </CardHeader>
        <CardContent className="p-4 flex-grow">
            <div className="space-y-3">
            <div className="flex items-center gap-2">
                <MapPin aria-hidden="true" className="h-4 w-4 shrink-0 text-muted-foreground" />
                <span className="text-md font-semibold">{house.location}</span>
            </div>
            <CardDescription className="text-sm text-muted-foreground line-clamp-2">
                {house.description}
            </CardDescription>
            <div className="flex items-center gap-2 pt-2">
                <User aria-hidden="true" className="h-4 w-4 shrink-0 text-muted-foreground" />
                <span className="text-sm text-muted-foreground">{house.owner}</span>
            </div>
            </div>
        </CardContent>
        <CardFooter className="p-4 pt-0">
            <RatingBadge rating={house.rating} ariaLabel={`Rated ${house.rating.toFixed(1)} out of 5`} />
        </CardFooter>
        </ListingCard>
    </EntityCardLink>
  );
}
