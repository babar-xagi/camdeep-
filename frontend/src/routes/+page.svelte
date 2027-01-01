<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet, mediaUrl } from '#lib/api';

	type HomeData = {
		hero: { title: string; subtitle: string; description: string; cta_button_text: string };
		features: { id: number; title: string; description: string; icon: string | null }[];
		skills: { slug: string; name: string; short_description: string; icon: string | null }[];
		testimonials: { id: number; author_name: string; author_title: string | null; content: string }[];
		recent_posts: { slug: string; title: string; excerpt: string; featured_image_url: string | null }[];
		stats: { skills: number; schools: number; programs: number };
	};

	let data = $state<HomeData | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			data = await apiGet<HomeData>('/home');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load the homepage.';
		}
	});
</script>

{#if error}
	<p class="mx-auto max-w-6xl px-4 py-16 text-red-700">{error}</p>
{:else if !data}
	<p class="mx-auto max-w-6xl px-4 py-16">Loading CAMDEEP...</p>
{:else}
	<section class="bg-navy text-white">
		<div class="mx-auto grid max-w-6xl gap-10 px-4 py-20 md:grid-cols-[1.2fr_0.8fr] md:items-center">
			<div>
				<p class="text-sm font-semibold uppercase tracking-[0.2em] text-gold">Grades 6-10</p>
				<h1 class="mt-4 text-5xl leading-tight md:text-6xl">{data.hero.title}</h1>
				<p class="mt-4 text-xl text-white/80">{data.hero.subtitle}</p>
				<p class="mt-6 max-w-xl text-white/70">{data.hero.description}</p>
				<div class="mt-8 flex flex-wrap gap-3">
					<a href="/programs" class="rounded-full bg-gold px-6 py-3 font-semibold text-navy">{data.hero.cta_button_text}</a>
					<a href="/schools" class="rounded-full border border-white/30 px-6 py-3 font-semibold">Partner schools</a>
				</div>
			</div>
			<div class="rounded-3xl bg-white/10 p-8">
				<div class="grid grid-cols-3 gap-4 text-center">
					<div>
						<p class="font-display text-4xl text-gold">{data.stats.skills}</p>
						<p class="text-sm text-white/70">Core skills</p>
					</div>
					<div>
						<p class="font-display text-4xl text-gold">{data.stats.programs}</p>
						<p class="text-sm text-white/70">Programs</p>
					</div>
					<div>
						<p class="font-display text-4xl text-gold">{data.stats.schools}</p>
						<p class="text-sm text-white/70">Schools</p>
					</div>
				</div>
			</div>
		</div>
	</section>

	<section class="mx-auto max-w-6xl px-4 py-16">
		<h2 class="text-4xl">Seven skills for real classrooms</h2>
		<div class="mt-8 grid gap-4 md:grid-cols-2 lg:grid-cols-4">
			{#each data.skills as skill}
				<a href={`/skills/${skill.slug}`} class="rounded-2xl border border-navy/10 bg-white p-5 shadow-sm hover:-translate-y-0.5">
					<p class="text-3xl">{skill.icon}</p>
					<h3 class="mt-3 text-xl">{skill.name}</h3>
					<p class="mt-2 text-sm text-navy/70">{skill.short_description}</p>
				</a>
			{/each}
		</div>
	</section>

	{#if data.features.length}
		<section class="bg-sand">
			<div class="mx-auto max-w-6xl px-4 py-16">
				<h2 class="text-4xl">Why schools choose CAMDEEP</h2>
				<div class="mt-8 grid gap-6 md:grid-cols-3">
					{#each data.features as feature}
						<div class="rounded-2xl bg-paper p-6">
							<p class="text-3xl">{feature.icon}</p>
							<h3 class="mt-3 text-2xl">{feature.title}</h3>
							<p class="mt-2 text-navy/70">{feature.description}</p>
						</div>
					{/each}
				</div>
			</div>
		</section>
	{/if}

	{#if data.testimonials.length}
		<section class="mx-auto max-w-6xl px-4 py-16">
			<h2 class="text-4xl">Voices from the classroom</h2>
			<div class="mt-8 grid gap-6 md:grid-cols-3">
				{#each data.testimonials as item}
					<blockquote class="rounded-2xl border border-navy/10 p-6">
						<p class="text-navy/80">“{item.content}”</p>
						<footer class="mt-4 font-semibold">{item.author_name}</footer>
						<p class="text-sm text-navy/60">{item.author_title}</p>
					</blockquote>
				{/each}
			</div>
		</section>
	{/if}

	{#if data.recent_posts.length}
		<section class="mx-auto max-w-6xl px-4 pb-8">
			<div class="flex items-end justify-between">
				<h2 class="text-4xl">Latest notes</h2>
				<a href="/blog" class="font-semibold text-blue">Read the blog</a>
			</div>
			<div class="mt-8 grid gap-6 md:grid-cols-3">
				{#each data.recent_posts as post}
					<a href={`/blog/${post.slug}`} class="overflow-hidden rounded-2xl border border-navy/10 bg-white">
						{#if post.featured_image_url}
							<img src={mediaUrl(post.featured_image_url)} alt="" class="h-40 w-full object-cover" />
						{/if}
						<div class="p-5">
							<h3 class="text-xl">{post.title}</h3>
							<p class="mt-2 text-sm text-navy/70">{post.excerpt}</p>
						</div>
					</a>
				{/each}
			</div>
		</section>
	{/if}
{/if}
