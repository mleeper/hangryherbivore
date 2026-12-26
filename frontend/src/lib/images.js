const files = import.meta.glob('../assets/fallbacks/*.jpg', { eager: true, import: 'default' });
const DEFAULT = '../assets/images/fallbacks/default.jpg';

const getFallback = (name) => files[`../assets/fallbacks/${name}.jpg`];
// Blog: real hero if it exists, otherwise a topic image
export async function blogImage(post) {
    if (!post) return { url: DEFAULT, isFallback: true, alt: '' };
    if (post.hero_image) return post.hero_image;
    const slug = post.categories?.[0]?.slug;
    const fallback = getFallback(slug) || DEFAULT;
    return { url: fallback, isFallback: true, alt: post.title };
}

// Recipes: real photo or null. Never a stock fallback.
export function recipeImage(recipe) {
    if (!recipe.image ) return null;
    return recipe.image ?? null;
}