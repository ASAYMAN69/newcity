import Image from 'next/image';
import Link from 'next/link';
import type { House } from '@/lib/data';
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { MapPin, User, Star } from 'lucide-react';
import { PlaceHolderImages } from '@/lib/placeholder-images';

type HouseCardProps = {
  house: House;
};

export function HouseCard({ house }: HouseCardProps) {
  const placeholder = PlaceHolderImages.find(p => p.id === house.id.toString());
  return (
    <Link href={`/rentals/${house.id}`} className="block group rounded-xl focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:ring-offset-background" aria-label={`View rental in ${house.location}`}>
        <Card className="overflow-hidden shadow-sm transition-all duration-300 ease-in-out group-hover:shadow-xl motion-safe:group-hover:-translate-y-1 motion-reduce:transform-none flex flex-col h-full">
        <CardHeader className="p-0">
            <div className="relative aspect-video">
            <Image
                src={placeholder?.imageUrl || `https://picsum.photos/seed/${house.id}/600/400`}
                alt={`House in ${house.location}`}
                fill
                className="object-cover transition-transform duration-500 motion-safe:group-hover:scale-105 motion-reduce:transform-none"
                data-ai-hint={placeholder?.imageHint || 'house exterior'}
            />
            </div>
            <div className="p-4 pb-0">
            <CardTitle className="text-2xl font-bold tracking-tight text-foreground">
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
            <Badge variant="secondary" className="flex items-center gap-1" aria-label={`Rated ${house.rating.toFixed(1)} out of 5`}>
            <Star aria-hidden="true" className="h-4 w-4 fill-amber-500 text-amber-500" />
            <span>{house.rating.toFixed(1)}</span>
            </Badge>
        </CardFooter>
        </Card>
    </Link>
  );
}
